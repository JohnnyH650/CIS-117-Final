
import tkinter as tk
from html.parser import HTMLParser
from collections import Counter
import sqlite3
class MyHTMLParser(HTMLParser):
    def __init__ (self):
        super().__init__()
        self.title=""
        self.count=None

    def handle_data(self, data):
   
        titleindex = data.find("title:")
        titleindex = titleindex+7
        endtitleindex=data[titleindex:].find("\n")
        self.title=data[titleindex:titleindex+endtitleindex-1]
        print("title", self.title)
        print("endtitle")
        copyrightindex=data[endtitleindex:].find("copyright")
        index = endtitleindex + copyrightindex
        ignore =["of","my","we","were","about","no","will","me","this","what","out","in","from","would","an","very","your","your","are","i","don't","when","i","him","who", "said","which","like","all","is","and", "he","was","as","that","with","but","his","had","on","so","if", "she","the","a","her","i","for","they","They're", "them","here","there","I","you","at","or","be","do","have","in","of","to","it","not","go","by"]
        words = data[index:].split()
        good_words=[]
        for word in words:
            w=""
            badcharacters=['"',"'",",","."]
            for character in word:
                if character not in badcharacters:
                    w=w+character
            if w not in ignore:
                
                good_words.append(w)
        count = Counter(good_words)
        word_count = []
        for key in count.keys():
            word_count.append([count[key],key])
        word_count.sort(reverse=True)
        self.topten=word_count[0:10]
        

    def get(self):
        return (self.title,self.topten)
    
def onbuttonclick1():
    print ("onbuttonclick1")
    global entry1
    title=entry1.get().lower()
    command = "select * from t where title = '" + title + "'"
    print(command)
    response = cursor.execute (command)
    fetch = response.fetchone()
    print (fetch, type(fetch))
    if fetch is None:
        text_output.insert(tk.END, "not found:" + title +"\n")
    else:
        text_output.insert(tk.END,fetch)
        

            
        
def onbuttonclick2():
    print ("onbuttonclick2")
    link = entry2.get()
    print ("link",link)
    from urllib.request import urlopen
    try:
        resp = urlopen(link)
    except ValueError:
        text_output.insert(tk.END,"bad URL")
        return 
    html = resp.read().decode().lower()
    parser.feed(html)
    title,topten=parser.get()
    text_output.insert(tk.END,title)
    for wordcount in topten:
        count=wordcount[0]
        word=wordcount[1]
        text_output.insert(tk.END," "+word)
        text_output.insert(tk.END," "+str(count))
    command="insert into t values("
    command=command+"'"+title+"'"
    for wordcount in topten:
        count=wordcount[0]
        word=wordcount[1]
        command=command+",'"+word+"'"
        command=command+","+str(count)
    command=command+")"
    print(command)
    response=cursor.execute(command)
    if response is None:
        text_output.insert(tk.END, "database insert failed")
    else:
        conn.commit()
            

if __name__ == "__main__":
    parser = MyHTMLParser()
    conn = sqlite3.connect('mydatabase.db')
    cursor = conn.cursor()
    try:   
        string = cursor.execute('create table t (Title varchar(100),word1 varchar(40),count1 int, word2 varchar (40), count2 int, word3 varchar(40), count3 int, word4 varchar(40), count4 int, word5 varchar(40), count5 int, word6 varchar(40), count6 int, word7 varchar(40), count7 int, word8 varchar(40), count8 int, word9 varchar(40),count9 int, word10 varchar(40),count10 int)')
    except:
        print ("T already exist")
    
    
    root = tk.Tk()
    root.title("Final text box")
    root.geometry ("300x500")
    label1= tk.Label(root, text="Book Title!", font=("Arial", 24), bg="white")
    label1.pack(pady=10)
    entry1 = tk.Entry(root)
    entry1.pack(pady=10)
    button1 = tk.Button(root, text="submit", command=onbuttonclick1)
    button1.pack(pady=50)
    label2 = tk.Label(root, text="Book URL!", font=("Arial", 24), bg="white")
    label2.pack(pady=10)
    entry2 = tk.Entry(root)
    entry2.pack(pady=10)
    button2 = tk.Button(root, text="submit", command=onbuttonclick2)
    button2.pack(pady=10)
    text_output = tk.Text()
    text_output = tk.Text(root, height=10, width=40, wrap=tk.WORD)
    text_output.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    root.mainloop()
    


def onbuttonclick1():
    print (onbuttonclick1)
def onbuttonclick2():
    print (onbuttonclick2)