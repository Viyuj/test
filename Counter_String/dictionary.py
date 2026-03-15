import random

dict_p = {
    "key1": "k1",
    "key2": 12,
    "key3": {"value": 1, "k2": 2}
}

def genRandomDictionary(count:int):
    dictionary= {}

    for i in range(count):
        dictionary['key'+  str(random.randint(1,100))] \
            = random.randint(1000, 9999)
    return dictionary

print(genRandomDictionary(10))


def sortDictionaryByKeys(dictionary: dict):
    keys = list(dictionary.keys())

    for i in range(len(keys)):
        swapped = False
        for j in range(0, len(keys) - i - 1):
            if keys[j] > keys[j + 1]:
                keys[j], keys[j+1] = keys[j+1], keys[j]
                swapped = True
        if not swapped:
            break

    newDict = {}
    for key in keys:
        newDict[key] = dictionary[key]

    return newDict

def sortDictionaryByValues(dictionary:dict):
    [
        (номер, значение)
        (номер, значение)
        (номер, значение)
    ]

    for i in range(len(values)):
        swapped = False
        for j in range(0, len(values) - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j+1] = values[j+1], values[j]
                swapped = True
        if not swapped:
            break

        newDict = {}
        keys = list(dictionary.keys())
        for index, value in values:
            newDict[keys[index]] = value

        return newDict

    genRandomDictionary() = genRandomDictionary(100)
    print(dictionary)

    sortedKeys = sortDictionaryByKeys(dictionary)
    print(sortedDict)
    sortedDict = sortDictionaryByValues(dictionary)
    print(sortedDict)

