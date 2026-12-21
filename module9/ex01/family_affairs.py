#!/usr/bin/env python3

def find_the_redheads(family):
    reds = list(filter(lambda k: family[k] == "red",family.keys()))
    return reds


dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}
print(find_the_redheads(dupont_family))