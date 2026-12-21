#!/usr/bin/env python3

def array_of_names(fl):
    new = [k.capitalize() + " " + fl[k].capitalize() for k in fl]
    return (new)

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_of_names(persons))