from genericpath import isfile
import os

banned = ['Images','.git','GenerateSidebar.py','_Sidebar.md']

sidebar = "## Menu\n"

def getTree(path, sidebar="",prefix="", add_folder=True):
  if add_folder:
    sidebar += "{} {}\n".format(prefix,os.path.basename(path))
  
  for file in os.listdir(path):
    if file in banned:
      continue

    file_path = os.path.join(path,file)
    filename = file.split('.')[0]

    if os.path.isfile(file_path):
      sidebar += "{}* [{}](./{})\n".format(prefix,filename,filename)
      continue

    sidebar += getTree(os.path.join(path,file),prefix="{}* ".format(prefix))

  return sidebar

sidebar = getTree("./",sidebar,add_folder=False)
with open('_Sidebar.md','w') as f:
  f.write(sidebar)
