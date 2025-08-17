
#Dictionary within a dictionary

x={"Name":"Kohli","age":34,"city":"Delhi","wife":{"Name":"Anushka","age":28}}

print(x["Name"],len(x))
print(x["wife"]["Name"])
print(x["wife"])

print(x.keys())
print(x.values())
print(x["wife"].values())


#creating dictionary using dict

#x=dict([10,20,30,40,50]) #error bcoz-->we get on only dict values-->keys are missing

x=dict([["Ajay",30],["James",40],["Amar",30]])
print(x)

#Normal lists cant be converted into dictionary, but nested lists can be converted into dictionary



 


