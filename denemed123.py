None
dict_form_moderns = {"CRİNGE": "garip ya da utandırıcı bir şey"
                    , "LOL": "komim bir şeye verilen cevap" ,
                     "CREEPY" : "ürkütücü",
                      }
word = input("anlamadığınız bir kelime yazın (hepsini büyük yazmayı unutmatın!):")
if word in dict_form_moderns.keys():
    print(dict_form_moderns[word])
else:
    print("malesef o sözlüğümüzde yok")
