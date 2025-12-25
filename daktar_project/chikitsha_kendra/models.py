from django.db import models

# todo: fix this mess later 😉
# Ustad means master/teacher but here it is doctor lol
class Ustad(models.Model):
    naam = models.CharField(max_length=100) # name
    bidya = models.CharField(max_length=100) # specialty/knowledge
    faka_ache = models.BooleanField(default=True) # is available?

    def __str__(self):
        return self.naam

# Bechara means helpless person, our patient
class Bechara(models.Model):
    naam = models.CharField(max_length=100)
    biye_hoyni = models.BooleanField(default=True) # unrelated field just for weirdness

    def __str__(self):
        return self.naam

# Milone means union/meeting
class Milone(models.Model):
    kokhon = models.DateTimeField() # When
    kar_sathe = models.ForeignKey(Ustad, on_delete=models.CASCADE) # With whom
    ke_asche = models.ForeignKey(Bechara, on_delete=models.CASCADE) # Who is coming

    def __str__(self):
        return f"{self.ke_asche} meeting {self.kar_sathe}"
