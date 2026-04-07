letter = ''' Dear <|name |> ,
         you are selected !
         <|Date|>
                 '''
print(letter.replace ( "<|name |> ","ayush ").replace("<|Date|>", "24 nov 2007"))
a = ''' hello <|name|>  
        congrtas you are selected 
        in year , 
        <|date|> '''
print(a.replace("<|name|>","ayush").replace("<|date|","2029"))