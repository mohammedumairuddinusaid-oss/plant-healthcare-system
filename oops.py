class plant:
    total_plants_scanned=0;
    def __init__(self,species,image_path,confidence_score=None):
       self.species=species
       self.image_path=image_path
       self.disease=None
       self.confidence_score=confidence_score
       plant.total_plants_scanned+=1

    def set_prediction(self,disease,confidence):
        self.disease=disease
        self.confidence_score=confidence
    def summary(self):
        return f"{self.species}-{self.disease}({self.confidence_score}%confidence)"


plt1=plant("tomato","//exb")
plt2=plant("banana","kkkk")
plt3=plant("pomegrante","//idkkd")

plt1.set_prediction("leaf blight",92)
plt2.set_prediction("healthy",98)
plt3.set_prediction("bacterial wilt",85)

print(plt1.summary())
print(plt2.summary())
print(plt3.summary())
print(plant.total_plants_scanned)