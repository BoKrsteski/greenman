#!/usr/bin/env python3

from data.colors import *
import os
import math
import time
from pathlib import Path
import sys
import json
import stat
# GREENMAN!


# ----------
# todos:

# TODO add PREVIEW for unwrap

# ----------


# checking OS (why is win=nt btw???)
if os.name == "nt":
    OS = "windows"
else:
    OS = "unix"

# finding the knownlist:
main_path = Path(__file__).resolve()
knownlist_path = os.path.join(os.path.dirname(main_path)+"/data/knownlist.json")
prefs_path = os.path.join(os.path.dirname(main_path)+"/data/prefs.json")

# link embed creator. name is what will be seen.
def mklink(url, Name=None):
    if Name is None:
        Name = url
    return f"\033]8;;{url}\033\\{Name}\033]8;;\033\\"

# convert a str to bool. used for prefs
def str2bool(v):
    v = str(v)
    if v.lower() in ("true", "1"):
        return True
    if v.lower() in ("false", "0"):
        return False
    print(f"{RED}ERROR:{RESET} Expected true/false, got {v!r}")
    sys.exit(0)


# trying to ping the knownlist
try:
    with open(knownlist_path, "r") as f:
        knownlist = json.load(f)
except FileNotFoundError:
    print(RED+"ERROR:"+YELLOW+" 'knownlist.json' could not be found!\n\n"+RESET+"please reinstall the .json from "+mklink("https://github.com/BoKrsteski/greenman/greenman_for_CLI/data/knownlist.json","the repo.")+"\nThen execute the following command:\n\n"+BLUE+"LINUX:\n"+RESET+f"mv (path to json) {knownlist_path}\n"+BLUE+"Windows CLI:\n"+RESET+f"move (path to json) {knownlist_path}")
    sys.exit(0)
if len(knownlist) == 0:
    print(RED+"ERROR:"+RESET+"'knownlist.json' is empty. please replace it!\n\nRedownload the .json from "+mklink("https://github.com/BoKrsteski/greenman/greenman_for_CLI/data/knownlist.json","the repo.")+f" Then, replace it. Find it here:\n{knownlist_path}")
    sys.exit(0)



# reading prefs
def readPrefs():
    # trying to ping prefs.json
    try:
        with open(prefs_path, "r") as f:
            prefs = json.load(f)
    except FileNotFoundError:
        print(RED+"ERROR:"+YELLOW+" 'prefs.json' could not be found!\n\n"+RESET+"please reinstall the .json from "+mklink("https://github.com/BoKrsteski/greenman/greenman_for_CLI/data/prefs.json","the repo.")+"\nThen execute the following command:\n\n"+BLUE+"LINUX:\n"+RESET+f"mv (path to json) {prefs_path}\n"+BLUE+"Windows CLI:\n"+RESET+f"move (path to json) {prefs_path}")
        sys.exit(0)
    if len(knownlist) == 0:
        print(RED+"ERROR:"+RESET+"'knownlist.json' is empty. please replace it!\n\nRedownload the .json from "+mklink("https://github.com/BoKrsteski/greenman/greenman_for_CLI/data/prefs.json","the repo.")+f" Then, replace it. Find it here:\n{prefs_path}")
        sys.exit(0)
    global AMOUNTWARN,FILETHRESHOLD,DIRTHRESHOLD,VERBOSITY,PREVIEW,AUTORMDIRS,IGNOREHIDDENFILES
    z = lambda x: prefs[x]["value"]
    AMOUNTWARN = z("amountwarn")
    FILETHRESHOLD =z("threshold_files")
    DIRTHRESHOLD =z("threshold_dirs")
    VERBOSITY = z("verbosity")
    PREVIEW=z("preview_changes")
    AUTORMDIRS=z("auto_delete_dirs")
    IGNOREHIDDENFILES=z("ignore_hidden_files")

readPrefs()

def setPref(list,pref,value):
    with open(prefs_path, "r") as f:
        prefs = json.load(f)
    if pref != "nil" and pref is not None and value is not None:
        if pref.lower() in prefs.keys():
            if prefs[pref]["type"] == "bool":
                newvalue = str2bool(value)
            elif prefs[pref]["type"] == "str":
                newvalue=value
            elif prefs[pref]["type"] == "int":
                newvalue=int(value)
        else:
            print(f"{RED}ERROR:{RESET} '{BLUE}{pref.lower()}{RESET}' is not a preference.")
            sys.exit(0)
    else:
        list = True
    if list:
        print() # for that sweet linebreak
        for i in prefs.keys():
            print(f"{YELLOW}{i}: {BLUE}{prefs.get(i)["value"]}{RESET}\n{SUBTLEGRAY}type: {GREEN}{prefs.get(i)["type"]}\n{SUBTLEGRAY}Default: {RED}{prefs.get(i)["default"]}\n{SUBTLEGRAY}Description: {RESET}{prefs.get(i)["description"]}\n")
    else:
        if pref.lower() in prefs.keys():
            prefs[pref]["value"]=newvalue
            with open(prefs_path,"w") as f:
                json.dump(prefs,f,indent=2)
            print(f"Preference {BLUE}{pref}{RESET} set to {RED}{value}{RESET}")
            readPrefs()
        else:
            print(f"{RED}ERROR:{RESET} Unknown preference: '{BLUE}{pref}{RESET}'")

def resetPrefs():
    with open(prefs_path,"r") as f:
        prefs = json.load(f)
    for i in prefs.keys():
        prefs[i]["value"] =  prefs[i]["default"]
    with open(prefs_path,"w") as f:
        json.dump(prefs,f,indent=2)
    print(GREEN+"succesfully reset preferences to default values!"+RESET)


def verb(msg):
    if VERBOSITY:
        print(msg)

def isNotHidden(file):
    hidden = True if file.startswith(".") else False
    if OS == "windows":
        try:
            if bool(os.stat(file).st_file_attributes & stat.FILE_ATTRIBUTE_HIDDEN):
                hidden = True
        except AttributeError:
            hidden = hidden
    return not hidden


def checkunwrapunit(i,absopath,finder,keyword,name):
    verb("diving deeper...")
    hitGold = False
    for x in [f for f in os.listdir(os.path.join(absopath,i))]:
        if hitGold:
            break
        aix = os.path.join(absopath,i,x)
        if os.path.isdir(aix):
            if checkunwrapunit(x, os.path.join(absopath,i), finder, keyword, name):
                hitGold = True
                break
        elif os.path.isfile(aix):
            for z in finder.keys():
                if aix.endswith(z) or z=="exec" and os.access(os.path.join(absopath,aix), os.X_OK):
                    if keyword != "nil" or name != "nil":
                        if keyword != "nil" and keyword not in aix:
                            break
                        if name != "nil" and Path(aix).stem != name and aix != name:
                            break
                    hitGold = True
                    verb(f"hit gold in {x}!")
                    break
    return hitGold


#functions as both a diagnostics and target amount prediction mechanism for for organizing and unrwrapping
def runcheck(mode,items,finder,absopath,known = False,only = "all",deep = False,keyword="nil",name="nil"):
    verb("commencing runcheck...")
    targets = []
    if mode == "FILE":
        global dirsForTargets
        dirsForTargets = []
        for i in items:
            #print(i)
            #print(Path(i).stem)
            #print(name)
            verb(f"item: {i}")
            if name != "nil" and Path(i).stem == name or i == name:
                dirsForTargets.append(name)
                targets.append(i)
            elif keyword != "nil" and keyword in i:
                dirsForTargets.append(keyword)
                targets.append(i)
            elif name =="nil" and keyword == "nil":
                for x in finder.keys():
                    if x == "exec" and os.access(os.path.join(absopath,i), os.X_OK):
                        carryOn = True
                        for a in knownlist.keys():
                            if i.endswith(a):
                                carryOn = False
                                break
                        if carryOn:
                            if x == "exec":
                                dirsForTargets.append("executables")
                                targets.append(i)
                    elif i.endswith(x):
                        dirsForTargets.append(finder.get(x))
                        targets.append(i)
                        break
                
    else:
        for i in items:
            verb(f"item: {i}")
            if known or only != "all":
                do=False
                for u in finder.keys():
                    if i == finder.get(u):
                        do=True
                        break
                    #TODO???
            else:
                do=True
            if do:
                if deep:
                    if checkunwrapunit(i,absopath,finder,keyword,name):
                        targets.append(i)
                else:    
                    for x in [f for f in os.listdir(os.path.join(absopath,i)) if os.path.isfile(os.path.join(absopath,i, f))]:
                        aix = os.path.join(absopath,i,x)
                        if only != "all":
                            for a in finder.keys():
                                if aix.endswith(a):
                                    break
                            else:
                                continue
                        if keyword != "nil" and keyword not in aix:
                            continue
                        if name != "nil" and Path(aix).stem != name and aix != name:
                            continue
                        targets.append(i) # nly touches dirs and sees if it contains a target, then reports back. One suffices.
                        # print(i)
                        break
                    
    verb(f"runcheck finished! Found {len(targets)} targets.")
    return targets


def organize(path,only,OneDir,keyword,strictName):
    verb("commencing organization...")
    if not os.path.isdir(path):
        print(RED+"FATAL:"+RESET+" target isn't a directory!")
    else:
        verb("compiling targets...")
        files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f)) and isNotHidden(f)]
        ventKnownlist = {}
        vent = False
        do_not_execute = False
        if len(files) == 0:
            print(RED+"FATAL:"+RESET+" No files in target directory!")
            do_not_execute = True
        if not only =="all":
            only = only.replace(" ","").split(",")
            for i in only:
                for u in knownlist.keys():
                    if i == u:
                        ventKnownlist[u] = knownlist.get(u)
                    vent = True
            if vent == False:
                print(YELLOW+"WARNING:"+RESET+" couldn't find only-item "+BLUE+f"'{only}'"+RESET)
                do_not_execute = True
        #finder is essentially the list of targets. Vented or not doesn't matter from now on.
        finder = ventKnownlist if vent else knownlist
        verb("initializing predictions and diagnostics...")
        targets = runcheck("FILE",files,finder,path,only=only,keyword=keyword,name=strictName) #diagnostic and prediction
        verb("targets compiled!")
        # warning user if predicted changes are a lot:
        verb(f"checking PREVIEW: {PREVIEW}")
        verb(f"checking AMOUNTWARN: {AMOUNTWARN} and FILETHRESHOLD: {FILETHRESHOLD}")
        if not do_not_execute:
            if PREVIEW:
                print(YELLOW+"\nThe following changes will be made:\n"+RESET)
                for i in targets:
                    print(f"{i}{SUBTLEGRAY} -> {BLUE}{dirsForTargets[targets.index(i)]}{RESET}")
                goOn = False
                while not goOn:
                    confirm=input("\nDo you wish to continue [y/n]?\n")
                    if confirm =="n":
                        do_not_execute == True
                        print(RED+"aborted."+RESET)
                        goOn = True
                        do_not_execute = True
                    elif confirm =="y":
                        goOn =True
                    else:
                        print(RED+"invalid input!"+RESET)
                    verb("AMOUNTWARN and FILETHRESHOLD ignored regardless because PREVIEW is True.")
            elif len(targets) >= FILETHRESHOLD and AMOUNTWARN:
                goOn = False
                while not goOn:
                    confirm = input(YELLOW+"WARNING:"+RESET+" This action will organize "+BLUE+str(len(targets))+RESET+" files. Do you wish to continue [y/n]?\n")
                    if confirm =="n":
                        do_not_execute == True
                        print(RED+"aborted."+RESET)
                        goOn = True
                        do_not_execute = True
                    elif confirm =="y":
                        goOn =True
                    else:
                        print(RED+"invalid input!"+RESET)
        if not do_not_execute:
            loc = "current dir" if path =="." else path
            verb(f"location: {loc}")
            if vent:
                print(f"only organizing {GREEN+str(len(targets))+RESET}" + BLUE+ " , ".join(ventKnownlist.keys()) + RESET+f" files {"including "+BLUE+f"'{keyword}' "+RESET if keyword != "nil" else ""}{f"named "+BLUE+f"'{strictName}' "+RESET if strictName != "nil" else ""}in " +BLUE+ loc + RESET+"...")
            else:
                print(f"organizing {BLUE+str(len(targets))+RESET} files {f"including "+BLUE+f"'{keyword}' "+RESET if keyword != "nil" else ""}{"named "+BLUE+f"'{strictName}' "+RESET if strictName != "nil" else ""}in "+BLUE+f"{loc}"+RESET+"...")
            curCyc = 0
            verb("initializing organizing functions...")
            for i in files:
                fileamt = len(targets) if len(targets) != 0 else len(files)
                curCyc = curCyc +1 if curCyc != fileamt else curCyc
                progress = math.floor(curCyc/len(files)*30)
                remainder = 30 - progress
                prprint=progress-1 if progress != 30 else progress
                Oprint = 1 if prprint != 30 else 0
                print(f"({BLUE}{curCyc}{RESET}/{BLUE}{fileamt}{RESET}) [{GREEN}{prprint*'='}{Oprint*'O'}{GRAY}{remainder*'-'}{RESET}]", end="\r")
                time.sleep(0.5/fileamt)
                onedirisFalse = False if OneDir != "off" else True
                if not vent and keyword!= "nil" or not vent and strictName != "nil":
                    if keyword!= "nil" and keyword in i:
                        os.makedirs(os.path.join(path,keyword
                    ), exist_ok=True)
                        os.rename(os.path.join(path,i), os.path.join(path,keyword
                    ,i))
                    elif Path(i).stem == strictName:
                        os.makedirs(os.path.join(path,strictName), exist_ok=True)
                        os.rename(os.path.join(path,i), os.path.join(path,strictName,i))
                else:
                    for u in finder.keys():
                        if i.endswith(u):
                            if keyword != "nil" and keyword in i:
                                os.makedirs(os.path.join(path,keyword
                            ), exist_ok=True)
                                os.rename(os.path.join(path,i), os.path.join(path,keyword
                            ,i))
                            elif Path(i).stem == strictName or i == strictName:
                                os.makedirs(os.path.join(path,strictName), exist_ok=True)
                                os.rename(os.path.join(path,i), os.path.join(path,strictName,i))
                            elif onedirisFalse:
                                selDir= finder.get(u)
                                os.makedirs(os.path.join(path,selDir), exist_ok=True)
                                os.rename(os.path.join(path,i), os.path.join(path,selDir,i))
                                break
                            else:
                                os.makedirs(os.path.join(path,OneDir), exist_ok=True)
                                os.rename(os.path.join(path,i), os.path.join(path,OneDir,i))
                                break
                    else:
                        if not onedirisFalse:
                            os.makedirs(os.path.join(path,OneDir), exist_ok=True)
                            os.rename(os.path.join(path,i), os.path.join(path,OneDir,i))
                        elif os.access(os.path.join(path,i), os.X_OK):
                            carryOn = True
                            for a in knownlist.keys():
                                if i.endswith(a):
                                    carryOn = False
                                    break
                            if carryOn:
                                os.makedirs(os.path.join(path,"executables"),exist_ok = True)
                                os.rename(os.path.join(path,i),os.path.join(path,"executables",i))
            print()

            print(GREEN+"done!"+RESET)


def unwrapunit(i,absopath,finder,keyword,name):
    for x in [f for f in os.listdir(os.path.join(absopath,i)) if isNotHidden(f)]:
        aix = os.path.join(absopath,i,x)
        if os.path.isdir(aix):
            unwrapunit(x,os.path.join(absopath,i),finder,keyword,name)
            empty = True
            for _ in os.scandir(aix):
                empty = False
                break
            if empty and AUTORMDIRS:
                os.rmdir(aix)
        elif os.path.isfile(aix):
            for z in finder.keys():
                # stupid debug stuff
                #print()
                #print(z)
                #print(aix)
                #print()
                if aix.endswith(z) or z=="exec" and os.access(os.path.join(absopath,aix), os.X_OK):
                    # print("this")
                    if keyword != "nil" or name != "nil":
                        if keyword != "nil" and keyword not in aix:
                            break
                        if name != "nil" and Path(aix).stem != name and aix != name:
                            break
                    number=2
                    fileExists = True if os.path.isfile(os.path.join(absopath,x)) else False
                    renamed = False
                    while fileExists:
                        renamed = True
                        number += 1
                        newName,extension = os.path.splitext(os.path.join(absopath,x))
                        newname = f"{newName}({number}){extension}"
                        fileExists = True if os.path.isfile(os.path.join(absopath,newname)) else False
                    if renamed:
                        os.rename(aix,os.path.join(absopath,newname))
                    else:
                        os.rename(aix,os.path.join(absopath,x))
                    break
    


def unwrap(path,only,deep,known,onlydir,keyword,name):
    verb("commencing unwrap...")
    absopath = os.path.abspath(path)
    do_not_execute = False
    if not os.path.isdir(path):
        print(RED+"FATAL:"+RESET+" target isn't a directory!")
    else:
        verb("compiling targets...")
        firstOnlydir=onlydir.replace("/","").split(",")
        onlydir =onlydir.split(",")
        dirs = [f for f in os.listdir(path) if os.path.isdir(os.path.join(path, f))] if onlydir[0] == "all" and len(onlydir) == 1 else [f for f in os.listdir(path) if os.path.isdir(os.path.join(path, f)) and f in firstOnlydir]
        if onlydir[0] != "all" and not set(dirs) == set(onlydir) and len(onlydir) > len(dirs):
            diff = [x for x in onlydir if x not in dirs]
            print(YELLOW+f"WARNING:"+RESET+" unresolved dirnames: '{",".join(diff)}' not found!\nContinuing with existing ones...")
        s = "s" if len(onlydir) > 1 else ""
        if len(dirs) == 0:
            if onlydir[0] == "all":
                print(RED+"FATAL:"+RESET+" No directories found to unwrap.")
            else:
                print(RED+"FATAL:"+RESET+f" No dirs by the name{s} '{",".join(onlydir)}' were found.")
            do_not_execute = True
        ventKnownlist = {}
        vent = False
        if not only =="all":
            only = only.replace(" ","").split(",")
            for i in only:
                for u in knownlist.keys():
                    if i == u:
                        ventKnownlist[u] = knownlist.get(u)
                    vent = True
            if vent == False:
                print(YELLOW+"WARNING: "+RESET+f"couldn't find only-item '{only}'")
                do_not_execute = True
        finder = ventKnownlist if vent else knownlist
        verb("initializing predictions...")
        targets = runcheck("DIR",dirs,finder,path,known,only,deep,keyword=keyword,name=name)
        verb("targets compiled!")
        if len(targets) == 0:
            do_not_execute = True
            print(RED+"ERROR:"+RESET+" No directories matching specified criteria found!")
        if not do_not_execute:
            verb(f"checking PREVIEW: {PREVIEW}")
            verb(f"checking AMOUNTWARN: {AMOUNTWARN} and DIRTHRESHOLD: {DIRTHRESHOLD}")
            if PREVIEW:
                print(YELLOW+"\nThe following directories will be affected:\n"+RESET)
                trigger = True
                for i in targets:
                    print(f"{SUBTLEGRAY if trigger else RESET}{i}{RESET}")
                    trigger = not trigger
                goOn = False
                while not goOn:
                    confirm=input("\nDo you wish to continue [y/n]?\n")
                    if confirm =="n":
                        do_not_execute == True
                        print(RED+"aborted."+RESET)
                        goOn = True
                        do_not_execute = True
                    elif confirm =="y":
                        goOn =True
                    else:
                        print(RED+"invalid input!"+RESET)
                verb("AMOUNTWARN and FILETHRESHOLD ignored regardless because PREVIEW is True.")
            elif len(targets) >= DIRTHRESHOLD and AMOUNTWARN:
                goOn = False
                while not goOn:
                    confirm = input(YELLOW+"WARNING:"+RESET+" This action will unwrap "+BLUE+str(len(targets))+RESET+" directories. Do you wish to continue [y/n]?\n")
                    if confirm =="n":
                        do_not_execute == True
                        print(RED+"aborted."+RESET)
                        goOn = True
                        do_not_execute = True
                    elif confirm =="y":
                        goOn =True
                    else:
                        print(RED+"invalid input!"+RESET)
        if not do_not_execute:
            loc = "current dir" if path =="." else path
            if vent:
                print("only unwrapping " + BLUE+" , ".join(ventKnownlist.keys()) +RESET+ " in " +BLUE+ loc +RESET+ "...")
            elif onlydir[0] != "all":
                print(f"only unwrapping the '{BLUE+",".join(onlydir)+RESET}' dir{s}...")
            elif known:
                print("only unwrapping known dirs in " + BLUE+loc +RESET+"...")
            else:
                print(f"unwrapping {BLUE+loc+RESET}...")
            curCyc = 0
            verb("initializing unwrapping...")
            for i in dirs:
                curCyc += 1
                diramt = len(targets)
                progress = math.floor(curCyc/len(dirs)*30)
                remainder = 30 - progress
                prprint=progress-1 if progress != 30 else progress
                Oprint = 1 if prprint != 30 else 0
                print(f"({BLUE}{curCyc}{RESET}/{BLUE}{diramt}{RESET}) [{GREEN}{prprint*'='}{Oprint*'O'}{GRAY}{remainder*'-'}{RESET}]", end="\r")
                time.sleep(0.3 /diramt)
                for u in finder:
                    if known:
                        do = True if i == finder.get(u) else False
                    else:
                        do=True
                    if do:
                        if deep:
                            unwrapunit(i,absopath,finder,keyword,name)
                            unwrapunit(i,absopath,finder,keyword,name)
                        else:    
                            for x in [f for f in os.listdir(os.path.join(absopath,i)) if os.path.isfile(os.path.join(absopath,i, f)) and isNotHidden(f)]:
                                aix = os.path.join(absopath,i,x)
                                if only != "all":
                                    for a in finder.keys():
                                        if aix.endswith(a):
                                            break
                                    else:
                                        continue
                                if keyword != "nil" or name != "nil":
                                    if keyword != "nil" and keyword not in aix:
                                        continue
                                    if name != "nil" and Path(aix).stem != name and aix != name:
                                        continue
                                number=1
                                fileExists = True if os.path.isfile(os.path.join(absopath,x)) else False
                                renamed=False
                                while fileExists:
                                    renamed=True
                                    number += 1
                                    newName,extension = os.path.splitext(os.path.join(absopath,x))
                                    newname = f"{newName}({number}){extension}"
                                    fileExists = True if os.path.isfile(os.path.join(absopath,newname)) else False
                                if renamed:
                                    os.rename(aix,os.path.join(absopath,newname))
                                else:
                                    os.rename(aix,os.path.join(absopath,x))
                for z in finder.keys():
                    if known or only != "all":
                        do = True if i == finder.get(z) else False
                    else:
                        do = True
                    if do:
                        if os.path.exists(os.path.join(absopath,i)):
                            empty = True
                            for _ in os.scandir(os.path.join(absopath,i)):
                                empty = False
                                break
                            if empty and AUTORMDIRS:
                                os.rmdir(os.path.join(absopath,i))
            print()    

            print(GREEN+"done!"+RESET)

#testing timestamp