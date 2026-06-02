car = {
    "model" : " toyota" ,
    "colour" : "blue" ,
    "year" : " 2007"
}
car ["name"] = "joe"
print(car)
car["model"]="361"
print(car)
car ["year"]="2026"
car.update({"tyres": 4})
car.pop("colour")
car.popitem()
car.clear()
print(car)
mrAfamily={
            "child 1":{
                        "namae":"emmanuel",
                        "date":"2018",
                        "gender":"male"
            },
            "child 2":{
                        "name":"jane",
                        "date":2025,
                        "gender":"female"
            }
}
print(mrAfamily["child 1"]["date"])
mrAfamily["child 2"]["gender"]="male"
print(mrAfamily["child 2"]["gender"])
car=[{ "name":"gle", "colour": "brown"},
     { "name":"corrola", "colour":"pimk"},
     { "name":"jeep", "colour":"red"}
]
print(car[0]["name"])
print(car[-1]["colour"])