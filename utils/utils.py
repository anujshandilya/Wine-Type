
def clean_data(dataa):
    alcohol = float(dataa['alcohol'])
    malic_acid = float(dataa['malic_acid'])
    ash = float(dataa['ash'])
    alcalinity_of_ash = float(dataa['alcalinity_of_ash'])
    magnesium = float(dataa['magnesium'])
    total_phenols = float(dataa['total_phenols'])
    flavanoids = float(dataa['flavanoids'])
    nonflavanoid_phenols = float(dataa['nonflavanoid_phenols'])
    proanthocyanins = float(dataa['proanthocyanins'])
    color_intensity = float(dataa['color_intensity'])
    hue = float(dataa['hue'])
    od280od315_of_diluted_wines = float(dataa['od280od315_of_diluted_wines'])
    proline = float(dataa['proline'])

    data_in_dict = {"alcohol":alcohol,
                    "malic_acid":malic_acid,
                    "ash":ash,
                    "alcalinity_of_ash":alcalinity_of_ash,
                    "magnesium":magnesium,
                    "total_phenols":total_phenols,
                    "flavanoids":flavanoids,
                    "nonflavanoid_phenols":nonflavanoid_phenols,
                    "proanthocyanins":proanthocyanins,
                    "color_intensity":color_intensity,
                    "hue":hue,
                    "od280/od315_of_diluted_wines":od280od315_of_diluted_wines,
                    "proline":proline}
    
    import pandas as pd
    df = pd.DataFrame([data_in_dict])

    return df

def tell_name(target):
    if target == 0:
        return "Cultivator 1"
    elif target == 1:
        return "Cultivator 2"
    elif target == 2:
        return "Cultivator 3"
    else:
        return "NA"
