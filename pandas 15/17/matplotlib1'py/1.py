import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv(r"C:\Users\HP\Desktop\python\pandas 15\17\matplotlib1'py\studyresult.csv")

x = df['hours']
y = df['marks']

plt.plot(x,y)
plt.xlabel("hours")
plt.ylabel("marks")
plt.title("student")
plt.show()