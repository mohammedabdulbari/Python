# URL Parsing
url = input("Enter the url : ")

protocol = url[:url.find(":"):]
domain = url[url.find(".") + 1: url.rfind("."):]
page = url[url.rfind("/")::]

print(f'''
protocol : {protocol}
domain : {domain}
page : {page}
''')
