"""Local motion controls in banner coordinates. No source artwork is rasterized here."""
from math import exp
from base64 import b64encode
from struct import pack
from zlib import compress, crc32

# x, y, horizontal and vertical falloff, travel vector in banner pixels
RIGS = [
 [(4.3, [(1105,138,132,128,2,4),(1170,292,139,102,-1,5),(1040,346,94,51,0,2)]),
  (2.6, [(1208,82,60,55,-3,3),(1050,102,53,53,2,-2),(1160,51,72,34,-2,2)]),
  (.64, [(843,383,25,14,0,2),(897,399,28,13,0,-2)])],
 [(3.9, [(985,147,141,134,-2,3),(969,287,180,102,0,6),(750,326,99,113,-2,3),(1228,425,80,90,1,2)]),
  (2.7, [(1098,67,63,60,-6,7),(951,30,45,28,4,2),(890,113,41,49,2,-4),(708,116,97,72,-4,10),(1118,326,68,52,-3,5)]),
  (3.4, [(1270,130,90,97,0,6),(853,270,75,48,2,-3),(788,180,78,54,4,6)])],
 [(4.1, [(739,267,114,117,-4,5),(795,439,131,78,1,5)]),
  (2.3, [(783,193,73,52,2,3),(677,250,48,73,-3,2)]),
  (.53, [(956,255,32,22,1,3),(1036,301,27,25,-1,-3),(919,268,31,25,0,1),(1016,339,26,36,0,-1)])]
]

def chunk(tag, payload):
    return pack('>I',len(payload))+tag+payload+pack('>I',crc32(tag+payload))

def field(points):
    # Low-resolution control texture, smoothly interpolated by the SVG renderer.
    w,h=212,134
    raw=bytearray()
    for row in range(h):
        raw.append(0)
        y=(row+.5)*4
        for col in range(w):
            x=552+(col+.5)*4
            u=v=0
            for cx,cy,rx,ry,dx,dy in points:
                k=exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)
                u+=dx*k
                v+=dy*k
            k=max(0,min(1,y/28,(536-y)/26,(x-633+y*.145)/28,(1400-x)/28))
            raw.extend((round(127.5+u*k*10),round(127.5+v*k*10),128))
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',pack('>IIBBBBB',w,h,8,2,0,0,0))+chunk(b'IDAT',compress(raw,9))+chunk(b'IEND',b'')
    return b64encode(png).decode()

def filters():
    result=''
    for i,rig in enumerate(RIGS):
        result+=f'<filter id="rig{i}" filterUnits="userSpaceOnUse" x="552" y="0" width="848" height="536" color-interpolation-filters="sRGB">'
        source='SourceGraphic'
        for j,(period,points) in enumerate(rig):
            result+=f'<feImage x="552" y="0" width="848" height="536" preserveAspectRatio="none" href="data:image/png;base64,{field(points)}" result="v{j}"/>'
            result+=f'<feDisplacementMap in="{source}" in2="v{j}" xChannelSelector="R" yChannelSelector="G" scale="0" result="pass{j}"><animate attributeName="scale" values="0;24;0;-15;0" keyTimes="0;.25;.5;.75;1" calcMode="spline" keySplines=".33 0 .67 1;.33 0 .67 1;.33 0 .67 1;.33 0 .67 1" begin="-{j*.37}s" dur="{period}s" repeatCount="indefinite"/></feDisplacementMap>'
            source=f'pass{j}'
        result+='</filter>'
    return result
