#!/bin/sh
# Generate a labeled comparison from the raw TilEm LCD captures.
set -eu
cd build/devices
label() {
    convert -size 208x144 xc:'#f2f4f6' -gravity center -font DejaVu-Sans-Bold \
        -pointsize 16 -fill '#203347' -annotate 0 "$1" miff:-
}
{
    for heading in 'TI-84 Plus' 'Stock 2^3' 'PlusSix 1/3' 'Factor X² − 9' 'Integral 0 to 2' 'Disabled 1/3'; do
        label "$heading"
    done
    for mode in classic mathprint; do
        label "$mode"
        for file in stock/power fraction/third factor/factor integral/integral integral/restored; do
            convert "4-253-$mode-$file.pbm" -sample 200% -bordercolor white -border 8 miff:-
        done
    done
} | montage miff:- -tile 6x -geometry +1+1 -background '#bdc8d1' comparison.png
