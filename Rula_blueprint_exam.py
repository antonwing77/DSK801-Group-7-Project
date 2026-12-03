# Please note it's not obligatory to use this code Rula gave us, but it could be helpfull


import...
my_header = {} #header will be different for each table
all_tables = []
for i in range (....):
    url = "...{i}"
    try:
        response = requests.get (url,headers = my_header) #new header that we should use
        html = response.text
        tables = pd.read_html(StringIO(html))
        all_tables.append (table[...]) #you might have different tables on one webpage, so be careful, use indexing to define which table
    except Exception as e:
        print("....")
    time.sleep(1.5) #to add pauses between request

df= pd.concat(all_tables)

#Data cleaning
#fillnd()
#dropna()
#replace()
#to numeric()

to_csv(...) #save your data here
