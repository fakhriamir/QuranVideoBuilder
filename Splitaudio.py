from pydub import AudioSegment
import math,os,glob
#AudioSegment.ffmpeg = "C:\\Users\\Amir-pc\\AppData\\Local\\Programs\\Python\\Python310\\Lib\\site-packages\\imageio_ffmpeg\\binaries\\"
#AudioSegment.ffmpeg = "C:\\ffmpeg-7.1-essentials_build\\ffmpeg-7.1-essentials_build\\bin\\"
global bpath

# Path
def getzero(input:int):
    nam=input
    if(len(str(input))==1):
        nam="00"+str(input)
    if(len(str(input))==2):
        nam="0"+str(input)
    return str(nam)


def split_audio(file_path, tim,suid): 
    
    audio = AudioSegment.from_file(bpath+file_path)
    tim.append(audio.duration_seconds*1000)
    stsum=-1
    b=1
    for i in tim:
        if(stsum==-1):
            stsum=0
            continue;
        start_time = int(stsum)
        end_time = int(i)
        segment = audio[start_time:end_time]
        output_file = bpath+"sp\\"+suid+""+getzero(b)+".mp3"
        
     
        segment.export(output_file, format="mp3")
        print(f"Exported: {output_file}")
        stsum=i
        b=b+1


bpath="F:\\qu\\sh\\sura\\OK\\"
txt_files = [f for f in glob.glob("*.txt",root_dir=bpath)]
#txt_files=["028.txt"]
for fil in txt_files:
    text_file = open(bpath+fil, "r", encoding='utf-8-sig')
    lines = text_file.read().split('\n')
    lines=list(filter(lambda b: b, lines))
    suid=fil.split('/')[-1].replace(".txt","")
    split_audio(fil.replace(".txt",".mp3"),lines,suid)
