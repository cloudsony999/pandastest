info=[
    "welcome to python\n",
    "lets learn list\n",
    "lets learn tuple\n",
    "lets learn pandas\n",
    "lets learn numpy",
]

w=open('munsi2.txt','w')

w.writelines(info) #it will write all contents of the list to the file
print('---done 2---')
w.close()