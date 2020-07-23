#! /usr/bin/env python
# -*- coding: utf-8 -*-

import os
import json
import shutil
import heapq

# a dict represents a set of folders
# a list represents a set of files and folders

def create_menu(content):
    f = open(os.getcwd() + "\\_posts\\menu.md", 'w', encoding='utf-8-sig', newline='')
    f.write(content)
    f.close

def read_conf(path):
    f = open(path, encoding='utf-8-sig', errors='ignore')
    s = json.loads(f.read())
    f.close
    return s

def operate_dict(d, content, level, path, files, prefix):
    for k, v in d.items():
        path_name = ''
        for i in str(k):
            path_name += '-' if i == ' ' else i
        os.mkdir(path + path_name)
        if level == 1:
            content += "## " + str(k) + "\n"
        elif level != 0:
            for i in range(level):
                content += "  "
            content += "* " + str(k) + "\n"
        content = operate_list(v, content, level + 1, path + path_name + "\\", files, prefix + (path_name if level != 0 else "") + "/")
    return content

def operate_list(l, content, level, path, files, prefix):
    for x in l:
        path_name = ''
        for i in str(x):
            path_name += '-' if i == ' ' else i
        if isinstance(x, dict):
            content = operate_dict(x, content, level, path, files, prefix)
        else:
            for i in range(1, level):
                content += "  "
            src_path = os.getcwd() + "\\_source\\" + str(x) + ".md"
            files.append((os.path.getctime(src_path), prefix + path_name, str(x)))
            shutil.copy(src_path, path + path_name + ".md")
            os.utime(path + path_name + ".md", (os.path.getatime(src_path), os.path.getctime(src_path)))
            content += "* [" + str(x) + "](" + prefix + path_name + ")\n"
    return content

            
def create_home(list):
    content = "<h1><center>What's new</center></h1>\n\n"

    h = []
    i = 0
    for x in list:
        i += 1
        heapq.heappush(h, x)
        if i > 10:
            heapq.heappop(h)

    l = [heapq.heappop(h) for i in range(len(h))]

    i = len(l) - 1
    while i >= 0:
        content += "* [" + l[i][2] + "](" + l[i][1] + ")\n"
        i -= 1

    f = open(os.getcwd() + "\\_posts\\home.md", 'w', encoding='utf-8-sig', newline='')
    f.write(content)
    f.close()

if __name__ == "__main__":
    path = os.getcwd() + "\\"

    if os.path.exists(path + "_posts"):
        shutil.rmtree(path + "_posts")

    content = "";
    content += "* [主页](/)\n";

    d = read_conf(path + "hierarchy.json")
    files = []
    content = operate_dict(d, content, 0, path, files, "")
    shutil.copy(path + "\\_source\\about.md", path + "\\_posts\\about.md")
    content += "- [关于](/about)\n"

    create_home(files)
    create_menu(content)

