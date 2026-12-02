#!/usr/bin/env python3

VERSION = "DevModeVersion"

from greenmancore import *
import argparse

# GREENMAN!

#test

helpDict = {"me":GREEN+"Here's some general tips & tricks for using greenman."+RESET+"\n\n"+YELLOW+"NOTE:"+RESET+" to see further help entries, type "+BLUE+"'greenman help list'"+RESET+"\n\nthe base components to use greenman are the "+YELLOW+"ORGANIZE"+RESET+" and "+YELLOW+"UNWRAP"+RESET+" functions.\nto receive further information on each,\ntype '"+BLUE+"greenman help organize"+RESET+"' or '"+BLUE+"greenman help unwrap"+RESET+"'\n\n"+YELLOW+"The order of arguments does not matter!"+RESET+"\n'"+BLUE+"greenman u -d -p /here"+RESET+"' will have the same effect as '"+BLUE+"greenman u -p /here -d"+RESET+"'.\n\n"+GREEN+"Love, greenman!"+RESET,"help": RED+"getting help for the help command is crazy..."+RESET+"\n\nAnyways, use 'greenman help' followed by a command to receive help on it.\nuse 'greenman help list' to list all comands you can get help with.",
"organize": "this command organizes files within the directory that you link afterwards \n\n"+BLUE+"ALIASES:"+RESET+"\norganize / o \n\n"+BLUE+"ARGS:"+RESET+" \n-p / --path :\nthe path to the dir you want organized. Defaults to current dir.\n\n-o / --only :\nused to filter for filetypes that you want organized. make sure to seperate with commas. \n\n--onedir :\nused to move all files in a directory into a singular further directory. Naming it is imperative.\nExample: greenman o --onedir everything   - Here, the name would be 'everything'\n\n-k / --keyword :\nfilters for files containing the provided string in their name.\n\n-k / --name :\nfilters for files with the same name as the provided string.\n\n"+BLUE+"EXAMPLES:"+RESET+"\ngreenman o   - organizes everything in current dir\ngreenman o .txt,.py   - only organizes python and text files in current dir \ngreenman o -p /home/user/Downloads   - organizes the downloads folder.",
"unwrap": "this command unwraps files from all Directories inside the target, meaning that it will return all files from further Directories back into the target. \n\n"+BLUE+"ALIASES:"+RESET+"\nunwrap / u\n\n"+BLUE+"ARGS:"+RESET+"\n-p / --path :\nthe path to the dir you want unwrapped. Defaults to current dir.\n\n-o / --only :\nused to filter for filetypes that you want unwrapped. make sure to seperate with commas.\n\n-d / --deep :\nUsed to unwrap all directories within your target recursively. if you set your target to '/target', greenman won't naturally search further than 2 layers, so '/target/stuff/morestuff' would get ignored. -d avoids this by searching everything recursively.\n\n-k / --known :\nThis command is used to filter the unwrapping process so it only includes directories that greenman created itself, So to say directly reverting the organize function without unwrpaping anything else.\nNOTE: It is recommended to use the knownlist to see if any of your unwanted firectories will be affected. Display it using 'greenman kl'.\n\n-d / --onlyDir :\nOnly unwraps directories that are named after this argument.\nExample: 'greenman u -D stuff,morestuff'. This would only unwrap the 'stuff' and 'morestuff' directories.\nMake sure to seperate with commas.\n\n"+BLUE+"EXAMPLES:"+RESET+"\ngreenman u   - unwraps current directory.\ngreenman u -p /path/to/stuff   - unwraps the '/path/to/stuff' directory\ngreenman u -d   - will recursively unwrap all directories in current dir.\ngreenman u -k   - will only unwrap known directories in current directory.\ngreenman u -D stuff,otherstuff,morestuff   - will only unwrap the 'stuff', 'otherstuff' and 'morestuff' Directories in current Directory.",
"knownlist": "the knownlist is a list of all filetypes and directory names known to greenman. Using the knownlist command shows all known extensions and what directory they result in.\n\n"+BLUE+"ALIASES:"+RESET+"\nknownlist / kl\n\n"+BLUE+"ARGS:"+RESET+"\n-s / --simple :\n-s displays a simpler view of the knownlist, only showing the directories known to greenman.\n\n-c / --check :\n-c checks your current directory to see if it holds any directories known to greenman. This is extremely useful if you want to use 'greenman o -k' because you can check what will be targeted before executing it.\n\n"+BLUE+"EXAMPLES:"+RESET+"\ngreenman kl   - displays the full knownlist\ngreenman knownlist -s   - displays a simplified version of the knownlist\ngreenman kl -c   - checks current dir for any directories that match one from the knownlist."}

#unit: "item": "(infotext)\n\nALIASES:\n(aliases)\n\nARGS:\n(args)\n\nEXAMPLES:\n(example)   - (explanation)"

def mklink(url, Name=None):
    if Name is None: 
        Name = url
    escape_mask = '\033]8;{};{}\033\\{}\033]8;;\033\\'
    return escape_mask.format(url,Name)

helpAliases = {"o": "organize","u":"unwrap","kl":"knownlist"}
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
p.add_argument("-k","--known", action="store_true")
p.add_argument("-D","--onlydir",type=str,default="all",help="only unwraps dirs mentioned in here")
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

args = parser.parse_args()

commands = {"organize": ["path","only","onedir","keyword","name"],"o": ["path","only","onedir","keyword","name"],"help": "item","unwrap":["path","only","deep","known","onlydir"],"u":["path","only","deep","known","onlydir"],"kl":["simple","check"],"knownlist":["simple","check"],
"v": "init","ver": "init","version":"init","smile":None}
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

