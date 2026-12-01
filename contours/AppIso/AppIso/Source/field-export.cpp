#include "field-export.h"
#include <QtCore/QSaveFile>
#include <QtCore/QJsonDocument>
#include <QtCore/QJsonObject>
#include <QtCore/QJsonArray>
#include <QtCore/QCryptographicHash>
#include <QtCore/QDir>
#include <QtCore/QtEndian>
#include <cstring>
#include <cmath>

bool ExportNumericField(const HeightField& hf, const QString& prefix,
    double sourceMin, double sourceMax, double displayMin, double displayMax, const ScalarField2* mask)
{
    QByteArray bytes;
    bytes.reserve(hf.GetSizeX()*hf.GetSizeY()*8);
    for (int j=0; j<hf.GetSizeY(); ++j)
        for (int i=0; i<hf.GetSizeX(); ++i)
        {
            double value=hf.at(i,j);
            if (!std::isfinite(value)) return false;
            quint64 bits;
            std::memcpy(&bits,&value,8);
            bits=qToLittleEndian(bits);
            bytes.append(reinterpret_cast<const char*>(&bits),8);
        }
    QSaveFile data(prefix+"field.bin");
    if (!data.open(QIODevice::WriteOnly) || data.write(bytes)!=bytes.size() || !data.commit()) return false;
    double lo,hi; hf.GetRange(lo,hi);
    Box2 box=hf.Array2::GetBox();
    QJsonObject meta{
        {"format_version",1},{"dtype","float64-le"},{"order","j-major, i-fast"},
        {"nx",hf.GetSizeX()},{"ny",hf.GetSizeY()},
        {"box",QJsonArray{box[0][0],box[0][1],box[1][0],box[1][1]}},
        {"range",QJsonArray{lo,hi}},{"source_isoline_range",QJsonArray{sourceMin,sourceMax}},
        {"display_isoline_range",QJsonArray{displayMin,displayMax}},
        {"height_unit","editor display units; not calibrated geographic elevations"},
        {"reconstruction","IsoLineTerrain::InterpolateField"},
        {"png_flip_y",true},{"png_bits",16},
        {"sha256",QString(QCryptographicHash::hash(bytes,QCryptographicHash::Sha256).toHex())}
    };
    if (mask)
    {
        QByteArray domain;
        for (int j=0;j<hf.GetSizeY();++j) for(int i=0;i<hf.GetSizeX();++i)
            domain.append(mask->Value(hf.ArrayVertex(i,j))>0 ? char(1):char(0));
        QSaveFile land(prefix+"domain.bin");
        if (!land.open(QIODevice::WriteOnly) || land.write(domain)!=domain.size() || !land.commit()) return false;
        meta["land_mask"]="domain.bin";
        meta["land_mask_sha256"]=QString(QCryptographicHash::hash(domain,QCryptographicHash::Sha256).toHex());
    }
    QSaveFile metadata(prefix+"field.json");
    QByteArray json=QJsonDocument(meta).toJson();
    if (!metadata.open(QIODevice::WriteOnly) || metadata.write(json)!=json.size() || !metadata.commit()) return false;
    return hf.CreateImage().flipped().save(prefix+"terrain.png");
}

int RunFieldRegression(const QString& prefix)
{
    if (!QDir().mkpath(prefix)) return 1;
    HeightField hf(Box2(Vector2(-2,-3),Vector2(6,9)),5,4);
    for (int j=0;j<4;++j) for (int i=0;i<5;++i)
    {
        Vector2 p=hf.ArrayVertex(i,j);
        hf(i,j)=2*p[0]+3*p[1]+7;
    }
    double lo,hi; hf.GetRange(lo,hi);
    if (!ExportNumericField(hf,prefix,lo,hi,lo,hi)) return 1;
    QImage image(prefix+"terrain.png");
    image=image.convertToFormat(QImage::Format_Grayscale16);
    if (image.width()!=5 || image.height()!=4) return 1;
    for (int j=0;j<4;++j) for (int i=0;i<5;++i)
    {
        const quint16* row=reinterpret_cast<const quint16*>(image.constScanLine(3-j));
        int expected=int((hf.at(i,j)-lo)/(hi-lo)*65535.0);
        if (std::abs(int(row[i])-expected)>1) return 1;
    }
    qInfo()<<"FIELD_REGRESSION_PASS";
    return 0;
}
