from pytube import YouTube


link = "https://youtu.be/inJPMmlgyPo?si=F2rbB6SuGb0Jw2_3"
youtube_1 = YouTube(link)
print(youtube_1.title)