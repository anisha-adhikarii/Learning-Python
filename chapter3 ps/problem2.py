letter = '''
      Dear <|Name|>,
      You are selected!
      <|Date|>
      '''
print(letter.replace("<|Name|>", "Anisha").replace("<|Date|>", "12th jan") )   