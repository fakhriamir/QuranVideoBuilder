import cv2,os
import numpy as np
import sqlite3
#from mutagen.mp3 import MP3 
from moviepy import editor  
import moviepy.editor as mp
imgfile = ""
video_dim = (1920, 1080)
fps = 100
duration = 3.0
start_center = (0.4, 0.6)
end_center = (0.5, 0.5)
start_scale = 0.7
end_scale = 1.0


def getaudio(sure:int):
    nam=sure
    if(len(str(sure))==1):
        nam="00"+str(sure)
    if(len(str(sure))==2):
        nam="0"+str(sure)
    return "F:\\qu\\ghamedi\\"+str(nam)+".mp3"



frames = []
tim=0
def addframe(aye:int , sure:int,dur:int):
    global tim
    num_frames = int((fps * (dur-tim))/1000)

    tim=dur
    img = cv2.imread('F:\\qu\\img\\page_fr\\'+str(sure)+'_'+str(aye)+'.jpg', cv2.IMREAD_COLOR)
    for alpha in np.linspace(0, 1, num_frames):
        
        """
        rx = end_center[0]*alpha + start_center[0]*(1-alpha)
        ry = end_center[1]*alpha + start_center[1]*(1-alpha)
        x = int(orig_shape[1]*rx)
        y = int(orig_shape[0]*ry)
        scale = end_scale*alpha + start_scale*(1-alpha)
        # determined how to crop based on the aspect ratio of width/height
        if orig_shape[1]/orig_shape[0] > video_dim[0]/video_dim[1]:
            h = int(orig_shape[0]*scale)
            w = int(h * video_dim[0] / video_dim[1])
        else:
            w = int(orig_shape[1]*scale)
            h = int(w * video_dim[1] / video_dim[0])
        # crop, scale to video size, and save the frame
        cropped = crop(img, x, y, w, h)
        """
        
        
        #img = cv2.imread(imgfile, cv2.IMREAD_COLOR)
        #scaled = cv2.resize(img, dsize=video_dim, interpolation=cv2.INTER_LINEAR)
        frames.append(img)


con = sqlite3.connect("F:\\qu\\DB\\sa3d_alghamidi.db")

cur = con.cursor()
cursure=-1
oldid=1
# The result of a "cursor.execute" can be iterated over by row
for x in range(114,0,-2):
    frames = []
    tim=0
    if(os.path.isfile("F:\\qu\\videoFR\\"+str(x)+"_.mp4")):
        continue
    print(str(x))
    for row in cur.execute('SELECT sura,ayah,dur FROM timings where sura='+str(x)+' and ayah!=999 order by sura,ayah'):
        """if(cursure==-1):
            cursure=row[0]
            oldid=row[0]
        #if(os.path.isfile("F:\\qu\\video\\"+str(row[0])+"_.mp4")):
        #    continue
        if(cursure!=row[0]):
            print(row[0])
            # write to MP4 file //fourcc = cv2.VideoWriter_fourcc(*'X264')
            print(len(frames))
            vidwriter = cv2.VideoWriter("F:\\qu\\video\\"+str(oldid)+".mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, video_dim)
            for frame in frames:
                vidwriter.write(frame)
            #vidwriter = vidwriter.set_audio(getaudio(row[0]))
            vidwriter.release()
            
            video = editor.VideoFileClip("F:\\qu\\video\\"+str(oldid)+".mp4") 
            audio = editor.AudioFileClip(getaudio(oldid)) 
            final_video = video.set_audio(audio) 
            final_video.write_videofile(fps=10, codec="libx264", filename="F:\\qu\\video\\"+str(oldid)+"_.mp4") 
        

            frames = []
            cursure=row[0]
            tim=0
        """
        addframe(row[1],row[0],row[2])
        oldid=row[0]
        #print(row[0])
    
    # write to MP4 file
    print(len(frames))
    vidwriter = cv2.VideoWriter("F:\\qu\\videoFR\\"+str(oldid)+".mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, video_dim)
    for frame in frames:
        vidwriter.write(frame)
    #vidwriter = vidwriter.set_audio(getaudio(row[0]))
    vidwriter.release()
   
    video = editor.VideoFileClip("F:\\qu\\videoFR\\"+str(oldid)+".mp4") 
    audio = editor.AudioFileClip(getaudio(oldid)) 
    final_video = video.set_audio(audio) 
    final_video.write_videofile(fps=10, codec="libx264", filename="F:\\qu\\videoFR\\"+str(oldid)+"_.mp4") 
    video.close()
    audio.close()
    os.remove("F:\\qu\\videoFR\\"+str(oldid)+".mp4")    

    # Be sure to close the connection
con.close()



