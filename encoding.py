text = """李明有一辆车。他每天开车去工作。
但是，他天天有罚单。
他把车放在这里——罚单。
他把车放在那里——罚单。
他把车放在很远的地方——还是罚单！
李明很生气。
第二天，他走路去工作。
"""

print("Original Chinese Text:")
print(text)

utf8_data = text.encode('utf-8')
print("\nUTF-8 Encoding:")
print(utf8_data.decode('utf-8'))

ansi_data = text.encode('cp1252', errors='replace')
print("\nANSI Encoding:")
print(ansi_data.decode('cp1252'))