import socket as soc
import struct,threading,pickle
host=soc.gethostbyname(soc.gethostname())
port=5050
address=(host,port)
server=soc.socket()
server.bind(address)
def streaming():
   connected=True
   server.listen(1)
   cnn,addr=server.accept()
   print(f"[New Connection] Connected to->{addr}")
   while connected:
      stream=conn.recv(1024)
      if not stream:
         connected=False
      if str(stream)=="close":
         connected=False
      if str(stream)[0:3]=="mp3":
          audio=open("test.mp3","rb")
          streamed=audio.readframes(1024)
          voice=pickle.dumps(streamed)
          output=struct.pack("Q",len(voice))+voice
          cnn.sendall(output)
      cmd=input("[what do you want to send?] ")
      cnn.send(cmd)
   conn.close()
   print (f"[Connection closed] to {addr}")
thread=threading.Thread(target=streaming,args=())
if __name__=="__main__":
   thread.start()

def change_send(pckt):
    actual_src = pckt[IP].src
    pckt[IP].src = "192.168.1.5"
    pckt[IP].tos = 1
    sendp(pckt)
    print("We changed source from " + actual_src + " to " + pckt[IP].src)


while 1:
    sniff(filter="ip src host 192.168.1.2", prn=change_send)
