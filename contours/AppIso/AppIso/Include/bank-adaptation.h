#pragma once
#include <algorithm>
#include <cmath>
#include <limits>
#include <vector>

struct BankPoint { double x,y,height; bool fixed; };
struct BankResult
{
    std::vector<double> heights;
    bool valid=true;
    int changed=0,raised=0,ambiguous=0;
    double maximumChange=0;
};

// Experimental compact transition. Inputs never mutated. No claim of an exact
// histogram, hard slope bound, or hydraulic validity follows from this blend.
inline BankResult AdaptBanks(const std::vector<BankPoint>& points,const std::vector<int>& course,double width)
{
    BankResult result;
    for(const auto& p:points) result.heights.push_back(p.height);
    if(width==0) return result;
    if(!std::isfinite(width)||width<0||course.size()<2) { result.valid=false;return result; }
    for(int id:course) if(id<0||id>=int(points.size())) {result.valid=false;return result;}
    for(std::size_t k=0;k+1<course.size();++k)
        if(std::hypot(points[course[k]].x-points[course[k+1]].x,points[course[k]].y-points[course[k+1]].y)==0)
        {result.valid=false;return result;}
    for(std::size_t i=0;i<points.size();++i)
    {
        const auto& p=points[i];
        if(p.fixed) continue;
        double best=std::numeric_limits<double>::max(),bed=0;
        int owner=-1;
        std::vector<double> distances,parameters;
        for(std::size_t k=0;k+1<course.size();++k)
        {
            const auto& a=points[course[k]];const auto& b=points[course[k+1]];
            double vx=b.x-a.x,vy=b.y-a.y;
            double raw=((p.x-a.x)*vx+(p.y-a.y)*vy)/(vx*vx+vy*vy);
            double t=std::clamp(raw,0.,1.);
            double d=std::hypot(p.x-a.x-t*vx,p.y-a.y-t*vy);
            distances.push_back(d);parameters.push_back(raw);
            if(d<best) {best=d;bed=(1-t)*a.height+t*b.height;owner=int(k);}
        }
        if(best>=width) continue;
        bool ambiguous=false;
        for(std::size_t k=0;k<distances.size();++k)
            if(std::abs(int(k)-owner)>2 && parameters[k]>0 && parameters[k]<1
                && distances[k]<width && distances[k]-best<width*.1) ambiguous=true;
        if(ambiguous) {++result.ambiguous;continue;}
        double t=best/width,smooth=t*t*(3-2*t);
        double h=smooth*p.height+(1-smooth)*bed;
        double delta=h-p.height;
        result.heights[i]=h;
        if(std::abs(delta)>1e-12) ++result.changed;
        if(delta>1e-12) ++result.raised;
        result.maximumChange=std::max(result.maximumChange,std::abs(delta));
    }
    // Do not partially apply an ambiguous overlap in a real river bend.
    if(result.ambiguous) result.valid=false;
    return result;
}
