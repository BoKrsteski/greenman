#!/usr/bin/env python3

VERSION = "DevModeVersion"

from greenmancore import *
import argparse

# GREENMAN!

#test
help_path = os.path.join(os.path.dirname(main_path)+"/data/helpEntries.json")
try:
    with open(help_path, "r") as f:
        helpDict = json.load(f)
except FileNotFoundError:
    print(RED+"ERROR:"+YELLOW+" 'knownlist.json' could not be found!\n\n"+RESET+"please reinstall the .json from "+mklink("https://github.com/BoKrsteski/greenman/greenman_for_CLI/data/knownlist.json","the repo.")+"\nThen execute the following command:\n\n"+BLUE+"LINUX:\n"+RESET+f"mv (path to json) {help_path}\n"+BLUE+"Windows CLI:\n"+RESET+f"move (path to json) {help_path}")
    sys.exit(0)
if len(knownlist) == 0:
    print(RED+"ERROR:"+RESET+"'knownlist.json' is empty. please replace it!\n\nRedownload the .json from "+mklink("https://github.com/BoKrsteski/greenman/greenman_for_CLI/data/knownlist.json","the repo.")+f" Then, replace it. Find it here:\n{help_path}")
    sys.exit(0)


helpAliases = {"o": "organize","u":"unwrap","kl":"knownlist","v": "version", "ver":"version"}
def GmanHelp(command):
    if command in helpDict.keys():
        print(helpDict.get(command))
    elif command == "list":
        print("list of help items:\n"+BLUE+"-------------------"+RESET)
        blu = False
        for i in helpDict.keys():
            toPrint = SUBTLEGRAY if blu else ""
            print(toPrint+i+RESET)
            blu = not blu
        print(BLUE+"-------------------\n"+RESET+"use - '"+BLUE+"greenman help (item)"+RESET+"' - to open its help entry")
    elif command in helpAliases.keys():
        print(helpDict.get(helpAliases.get(command)))
    else:
        print(YELLOW+"unknown command: "+RESET+command)


def checkPref(list,name,value):
    if name in ["default","defaults","def","reset"]:
        if value is not None:
            print(f"{RED}ERROR:{RESET} default takes no args!")
        else:
            do_not_execute = False
            goOn=False
            while not goOn:
                confirm = input(YELLOW+"WARNING:"+RESET+" This action will reset "+BLUE+"all"+RESET+" your preferences. Do you wish to continue [y/n]?\n")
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
                resetPrefs()
    else:
        newvalue = str2bool(value) if name is not None and value is not None else None
        list = list if newvalue is not None else True
        setPref(list,name,newvalue)

def knownList(simple,check):
    if check:
        dirs = [f for f in os.listdir(".") if os.path.isdir(os.path.join(".",f))]
        print(SUBTLEGRAY+"Displaying all directories in current dir that are on the knownlist:"+RESET)
        print("--------------------------------------------------------------------")
        anyIn = False
        for i in dirs:
            if i in knownlist.values():
                print("-"+BLUE+"   "+i+RESET)
                anyIn = True
        if not anyIn:
            print(BLUE+"    None..."+RESET)
        print("--------------------------------------------------------------------")
        
    elif simple:
        col = BLUE
        for i in list(set(knownlist.values())):
            print(col+i+RESET)
            col = BLUE if col == GREEN else GREEN
    else:   
        for i,u in knownlist.items():
            print(f"{i} "+GREEN+"->"+BLUE+f" {u}"+RESET)

def smile():

    # perhaps ill have to find a better ascii smiley. This one isn't super format compatible

    print("\033[32m"+r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣶⠾⠛⠛⠋⠉⠛⠛⠷⢶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣠⣾⠟⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣷⣄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣴⠟⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣧⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣸⡏⠀⠀⠀⠀⣴⣶⡆⠀⠀⠀⠀⢠⣶⣦⠀⠀⠀⠀⢹⣇⠀⠀⠀⠀
⠀⠀⠀⢠⣿⠀⠀⠀⠀⠀⠛⠟⠃⠀⠀⠀⠀⠘⠻⠛⠀⠀⠀⠀⠀⣿⡄⠀⠀⠀
⠀⠀⠀⢸⣿⠀⠀⠀⠀⢠⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡄⠀⠀⠀⠀⢸⡇⠀⠀⠀
⠀⠀⠀⠘⣿⠀⠀⠀⠀⠸⣧⠀⠀⠀⠀⠀⠀⠀⠀⣼⡏⠀⠀⠀⠀⣿⠇⠀⠀⠀
⠀⠀⠀⠀⢻⣇⠀⠀⠀⠀⠙⢷⣦⣀⡀⠀⣀⣠⡾⠋⠀⠀⠀⠀⢰⡟⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢻⣦⠀⠀⠀⠀⠀⠈⠉⠙⠋⠉⠉⠀⠀⠀⠀⠀⣰⡟⠁⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠙⢷⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣾⠏⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠙⠻⢶⣤⣄⣀⣀⣀⣀⣠⣤⡶⠟⠋⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⠉⠉⠉⠁⠀⠀⠀⠀⠀⠀
"""+"\033[0m")

def ver(Isinit):
    if Isinit:
        print(BLUE+"Installing greenman...")
        print(GREEN+r"""
 ██████╗ ██████╗ ███████╗███████╗███╗   ██╗███╗   ███╗ █████╗ ███╗   ██╗
██╔════╝ ██╔══██╗██╔════╝██╔════╝████╗  ██║████╗ ████║██╔══██╗████╗  ██║
██║  ███╗██████╔╝█████╗  █████╗  ██╔██╗ ██║██╔████╔██║███████║██╔██╗ ██║
██║   ██║██╔══██╗██╔══╝  ██╔══╝  ██║╚██╗██║██║╚██╔╝██║██╔══██║██║╚██╗██║
╚██████╔╝██║  ██║███████╗███████╗██║ ╚████║██║ ╚═╝ ██║██║  ██║██║ ╚████║
 ╚═════╝ ╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═══╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝
        """+RESET)
        print(GREEN+"Greenman successfully installed!"+RESET)
    print(BLUE+"Greenman is at " + VERSION +RESET)

def str2bool(v):
    v = str(v)
    if v.lower() in ('true', '1', 'yes'):
        return True
    if v.lower() in ('false', '0', 'no'):
        return False
    raise argparse.ArgumentTypeError(f'{RED}ERROR:{RESET} Expected true/false, got {v!r}')


parser = argparse.ArgumentParser(prog='greenman')
subparsers = parser.add_subparsers(dest='command', required=False)

p = subparsers.add_parser('organize', aliases=['o'], help='Organize a directory')
p.add_argument("-p", "--path", type=str, default=".",help="the path to the dir you want organized. Default is your current dir")
p.add_argument("-o", "--only",type=str,default="all",help="'only' is used if you want to only organize certain files by filetype/extension.")
p.add_argument("--onedir", type=str,default="off",help="puts all files in only one directory. Set the directory's name right after the argument.")
p.add_argument("-k", "--keyword",type=str,default="nil",help="'keyword' is used if you want to only organize certain files by name. This searches if the name INCLUDES the given string.")
p.add_argument("-n", "--name",type=str,default="nil",help="'name' is used if you want to only organize certain files by name. This searches if the name IS the given string. If it's any different, It'll be ignored.")
p.set_defaults(func=organize)

p=subparsers.add_parser("help", help="better way of receiving help. follow up by command you need help with")
p.add_argument("item", nargs="?",default="me",help="the command you need help with.")
p.set_defaults(func=GmanHelp)

p=subparsers.add_parser("unwrap",aliases=["u"], help="unwrap organized files back to their original state.")
p.add_argument("-p", "--path", type=str, default=".",help="the path to the directory that will be unwrapped")
p.add_argument("-o","--only",type=str,default="all",help="'only' is used if you want to only unwrap certain files.")
p.add_argument("-d","--deep", action="store_true")
p.add_argument("-K","--known", action="store_true") # TODO tell the people about this!
p.add_argument("-D","--onlydir",type=str,default="all",help="only unwraps dirs mentioned in here")
p.add_argument("-k", "--keyword",type=str,default="nil",help="'keyword' is used if you want to only unwrap certain files by name. This searches if the name INCLUDES the given string.")
p.add_argument("-n", "--name",type=str,default="nil",help="'name' is used if you want to only unwrap certain files by name. This searches if the name IS the given string. If it's any different, It'll be ignored.")
p.set_defaults(func=unwrap)

p=subparsers.add_parser("version", aliases = ["v","ver"],help="displays current version")
p.add_argument("--init", action="store_true")
p.set_defaults(func = ver)

p=subparsers.add_parser("knownlist", aliases = ["kl","klist"],help="list all entries to the known list. important for 'greenman u -k'.")
p.add_argument("-s","--simple", action="store_true",help="view a simplified version with only target dirs") # TODO add to help
p.add_argument("-c","--check", action="store_true",help="check if current dir contains any dirs that are in the knownlist") # TODO add to help
p.set_defaults(func = knownList)

p=subparsers.add_parser("smile",help="let greenman smile at you :)")
p.set_defaults(func = smile)

p=subparsers.add_parser("preference", aliases = ["pref","prefs","preferences"],help="change the preferences.")
p.add_argument("-l","--list", action="store_true",help="list all prefs") 
p.add_argument("name", nargs="?",help="set a preference") # TODO add to help
p.add_argument('value', nargs='?', type=str2bool, help='true or false')
p.set_defaults(func = checkPref) # TODO MAKE FUNCTION


args = parser.parse_args()

commands = {"organize": ["path","only","onedir","keyword","name"],"o": ["path","only","onedir","keyword","name"],"help": "item","unwrap":["path","only","deep","known","onlydir","keyword","name"],"u":["path","only","deep","known","onlydir","keyword","name"],"kl":["simple","check"],"knownlist":["simple","check"],
"v": "init","ver": "init","version":"init","smile":None,"preference":["list","name","value"],"pref":["list","name","value"],"prefs":["list","name","value"],"preferences":["list","name","value"]}
if args.command in commands.keys():
    commandContents = commands.get(args.command)
    params = False
    if isinstance(commandContents, list):
        paramlist=[]
        for i in commandContents:
            paramlist.append(getattr(args,i,"nope"))
        params=tuple(paramlist)
    else:
        if commandContents is not None:
            params = ((getattr(args,commandContents, "nope")),)
    if params:
        args.func(*params)
    else:
        args.func()
elif not args.command:
    print("how can I help you today?")

