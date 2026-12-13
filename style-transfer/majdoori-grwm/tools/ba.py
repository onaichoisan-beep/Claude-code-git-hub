import cv2,numpy as np,sys
name,out=sys.argv[1],sys.argv[2]
BG=(232,241,249)
def pair(before,after):
    b=cv2.resize(cv2.imread(before),(540,960),interpolation=cv2.INTER_AREA); a=cv2.imread(after)
    W=40+540+60+1080+40; H=120+1920+40
    c=np.full((H,W,3),BG,np.uint8)
    c[560:1520,40:580]=b; c[120:2040,640:1720]=a
    f=cv2.FONT_HERSHEY_DUPLEX
    cv2.putText(c,'BEFORE',(40,535),f,2.2,(30,30,30),5,cv2.LINE_AA)
    cv2.putText(c,'AFTER',(640,95),f,2.2,(30,30,30),5,cv2.LINE_AA)
    return c
p1=pair('render/out/f_00046.jpg',f'an/{name}_45.jpg'); p2=pair('render/out/f_00301.jpg',f'an/{name}_300.jpg')
img=np.hstack([p1,p2]); img=cv2.resize(img,None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA)
cv2.imwrite(out,img,[cv2.IMWRITE_JPEG_QUALITY,92]); print(img.shape)
