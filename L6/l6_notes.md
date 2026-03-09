bishop - bedzie problem z jakas klasa bo chyba N=14 a jest jeszcze kolorowy bishop oprocz white black
Jak juz wytrenujemy model to wyprintowac statystyki zeby wiedziec od czego zaczynamy
trzeba bedzie troche pokombinowac z frunckaja GeneralizedRCNN bo duzo tam nie potrzebne my wlaczamy ewaluacje, chcemy wyciagnac proposals i co to jest

ale tak wyciagnac zeby sie wykonalo self.transform.postprocess

im wiecej proposali tym dluzej bedzie badanie parametrów w ostatnim zadaniu, ale mozna to jakos batchowac dlatego nie bedzie to liniowo wydluzac

trenowac max 5h
jesli 20 to duzo

mozna dodac augumentacje (hflipy juz są i to sie uzywa raczej)