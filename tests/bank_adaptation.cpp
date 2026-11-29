#include "bank-adaptation.h"
#include <iostream>

int main()
{
    std::vector<BankPoint> p={{0,0,0,true},{0,100,0,true},{10,50,1,false},{100,50,1,false},{10,30,1,true}};
    auto off=AdaptBanks(p,{0,1},0);
    for(std::size_t i=0;i<p.size();++i) if(off.heights[i]!=p[i].height) return 1;
    auto on=AdaptBanks(p,{0,1},20);
    if(!on.valid || std::abs(on.heights[2]-.5)>1e-12 || on.changed!=1) return 2;
    if(on.heights[0]!=0 || on.heights[1]!=0 || on.heights[3]!=1 || on.heights[4]!=1) return 3;
    if(p[2].height!=1 || AdaptBanks(p,{0,1},-1).valid) return 4;
    p[0].height=p[1].height=.2;p[2].height=.1;
    auto raised=AdaptBanks(p,{0,1},20);
    if(raised.raised!=1 || std::abs(raised.heights[2]-.15)>1e-12) return 5;
    std::vector<BankPoint> bend={{0,0,0,true},{0,50,0,true},{0,100,0,true},{10,100,0,true},
                               {10,50,0,true},{10,0,0,true},{5,25,1,false}};
    auto ambiguous=AdaptBanks(bend,{0,1,2,3,4,5},20);
    if(ambiguous.valid || ambiguous.ambiguous==0) return 6;
    std::cout<<"BANK_REGRESSION_PASS\n";
}
