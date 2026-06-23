import pandas as  pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

data =pd.read_csv(r"C:\Users\preme\Downloads\diabetes.csv")
X = data[['Age', 'BMI', 'Glucose', 'BloodPressure']]
y = data['Outcome']
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2)
model = LogisticRegression()
model.fit(X_train, y_train)
print("Accuracy:", model.score(X_test, y_test))
patient1 = pd.DataFrame([[45,32,180,85]], columns=['Age', 'BMI', 'Glucose', 'BloodPressure'])
print(model.predict(patient1))
patient2 = pd.DataFrame([[25,22,95,70]], columns=['Age', 'BMI', 'Glucose', 'BloodPressure'])
print(model.predict(patient2))

