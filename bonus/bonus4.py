filenames = ['1.Raw Data.txt', '2.Reports.txt', '3.Presentations.txt']
#strings are immutable and lists are muttable. thats why str[1] = 'a' doesnt work, but a list[2] = 'f' does.
for filename in filenames:
    filename = filename.replace('.','_',1)
    print(filename)

#tuple a list that is immutable with just changing the [] to (). done
filenames1 = ('1.Raw Data.txt', '2.Reports.txt', '3.Presentations.txt')
print(type(filenames1))






# exercises code
language = "pytgon"
language = language.replace('g', 'h')
print(language)


usernames = ['the blueman', 'sorted hedgehog', 'infinite lagoon']
for user in usernames:
     print(user.replace(' ', '_'))

seconds = [1.23, 1.45, 1.02]
current = 1.11
seconds.append(current)
print(seconds)


