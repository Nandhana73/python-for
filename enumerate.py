languages = ['Spanish', 'English', 'Russian', 'Chinese']

print(list(enumerate(languages)))


languages = ['Spanish', 'English', 'Russian', 'Chinese']

for index, language in enumerate(languages, 1):
    print(f'Index {index} and language {language}')