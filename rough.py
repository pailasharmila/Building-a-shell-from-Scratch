import os
import shlex  #this library is used for simple lexical analysis,specifically to parse strings using rules similar to the Unix shell (like Bash).
def checking_greater_than_writing_to_file(tokens)->str:
   #This function checks whether the tokens list contains the  '>' symbol or not,and writes to the file
   file_=None
   for i in range(len(tokens)):
        if tokens[i]=='>' or tokens[i]=='1>':
            if i + 1 < len(tokens):
               file_=tokens[i+1]
               content = " ".join(tokens[:i])
               with open(file_,"w") as f:
                  f.write(content)
            break
        
   return file_

def checking_two_greater_than(tokens)->int:
    #This function checks for '2>' symbol and returns the index at which it is present , if it not present then it return 0
   for i in range(len(tokens)):
      if tokens[i]=='2>':
           return i+1  # here we are adding 1 to the index because the number we are returning should match with the exact tokens
   return 0
       



def main():
    command=input("$ ")

    while(command!="exit"):
        tokens=shlex.split(command) #shlex splits the sentence/command into words seperated by space and combines to a list
        cmd=tokens[0]
        
        if(cmd=="echo"):
               if len(tokens) > 1:
                     file_ = checking_greater_than_writing_to_file(tokens[1:])
                     if not file_:
                        print(" ".join(tokens[1:]))
               else:
                     print()
     
       
        elif(cmd=="cat") : 
            index=checking_two_greater_than(tokens[1:]) 
            print ("2> is present at",index)
            if index!=0:
               file_names=tokens[1:index]
            else:
                file_names=tokens[1:]
            contents=""
            errors_=""
            for file in file_names:
               if os.path.exists(file):
                 with open(file,'r') as file:
                    contents+=file.read()
               else:
                  errors_+=f"cat: {file}: No such file or directory"
            if index!=0:
                error_file=tokens[index+1]
                with open(error_file,'w') as error_file:
                    error_file.write(errors_)
            print(contents)
            
        else:
         print(f"{command}: command not found")
         
        
        command=input("$ ")
        
        
    
    


if __name__ == "__main__":
    main()
