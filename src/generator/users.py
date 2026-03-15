
import random
users = [
    {"user_id":"U0001","device_type":"Mobile","country":"USA","city":"San Diego"},
    {"user_id":"U0002","device_type":"Desktop","country":"USA","city":"Los Angeles"},
    {"user_id":"U0003","device_type":"Tablet","country":"USA","city":"San Francisco"},
    {"user_id":"U0004","device_type":"Mobile","country":"USA","city":"New York"},
    {"user_id":"U0005","device_type":"Desktop","country":"USA","city":"Chicago"},

    {"user_id":"U0006","device_type":"Mobile","country":"Canada","city":"Toronto"},
    {"user_id":"U0007","device_type":"Desktop","country":"Canada","city":"Vancouver"},
    {"user_id":"U0008","device_type":"Tablet","country":"Canada","city":"Montreal"},
    {"user_id":"U0009","device_type":"Mobile","country":"Canada","city":"Calgary"},
    {"user_id":"U0010","device_type":"Desktop","country":"Canada","city":"Ottawa"},

    {"user_id":"U0011","device_type":"Mobile","country":"UK","city":"London"},
    {"user_id":"U0012","device_type":"Desktop","country":"UK","city":"Manchester"},
    {"user_id":"U0013","device_type":"Tablet","country":"UK","city":"Birmingham"},
    {"user_id":"U0014","device_type":"Mobile","country":"UK","city":"Liverpool"},
    {"user_id":"U0015","device_type":"Desktop","country":"UK","city":"Leeds"},

    {"user_id":"U0016","device_type":"Mobile","country":"Germany","city":"Berlin"},
    {"user_id":"U0017","device_type":"Desktop","country":"Germany","city":"Munich"},
    {"user_id":"U0018","device_type":"Tablet","country":"Germany","city":"Hamburg"},
    {"user_id":"U0019","device_type":"Mobile","country":"Germany","city":"Frankfurt"},
    {"user_id":"U0020","device_type":"Desktop","country":"Germany","city":"Cologne"},

    {"user_id":"U0021","device_type":"Mobile","country":"Japan","city":"Tokyo"},
    {"user_id":"U0022","device_type":"Desktop","country":"Japan","city":"Osaka"},
    {"user_id":"U0023","device_type":"Tablet","country":"Japan","city":"Kyoto"},
    {"user_id":"U0024","device_type":"Mobile","country":"Japan","city":"Yokohama"},
    {"user_id":"U0025","device_type":"Desktop","country":"Japan","city":"Nagoya"},

    {"user_id":"U0026","device_type":"Mobile","country":"Australia","city":"Sydney"},
    {"user_id":"U0027","device_type":"Desktop","country":"Australia","city":"Melbourne"},
    {"user_id":"U0028","device_type":"Tablet","country":"Australia","city":"Brisbane"},
    {"user_id":"U0029","device_type":"Mobile","country":"Australia","city":"Perth"},
    {"user_id":"U0030","device_type":"Desktop","country":"Australia","city":"Adelaide"},

    {"user_id":"U0031","device_type":"Mobile","country":"France","city":"Paris"},
    {"user_id":"U0032","device_type":"Desktop","country":"France","city":"Lyon"},
    {"user_id":"U0033","device_type":"Tablet","country":"France","city":"Marseille"},
    {"user_id":"U0034","device_type":"Mobile","country":"France","city":"Toulouse"},
    {"user_id":"U0035","device_type":"Desktop","country":"France","city":"Nice"},

    {"user_id":"U0036","device_type":"Mobile","country":"Spain","city":"Madrid"},
    {"user_id":"U0037","device_type":"Desktop","country":"Spain","city":"Barcelona"},
    {"user_id":"U0038","device_type":"Tablet","country":"Spain","city":"Valencia"},
    {"user_id":"U0039","device_type":"Mobile","country":"Spain","city":"Seville"},
    {"user_id":"U0040","device_type":"Desktop","country":"Spain","city":"Bilbao"},

    {"user_id":"U0041","device_type":"Mobile","country":"Brazil","city":"Sao Paulo"},
    {"user_id":"U0042","device_type":"Desktop","country":"Brazil","city":"Rio de Janeiro"},
    {"user_id":"U0043","device_type":"Tablet","country":"Brazil","city":"Brasilia"},
    {"user_id":"U0044","device_type":"Mobile","country":"Brazil","city":"Salvador"},
    {"user_id":"U0045","device_type":"Desktop","country":"Brazil","city":"Fortaleza"},

    {"user_id":"U0046","device_type":"Mobile","country":"India","city":"Mumbai"},
    {"user_id":"U0047","device_type":"Desktop","country":"India","city":"Delhi"},
    {"user_id":"U0048","device_type":"Tablet","country":"India","city":"Bangalore"},
    {"user_id":"U0049","device_type":"Mobile","country":"India","city":"Hyderabad"},
    {"user_id":"U0050","device_type":"Desktop","country":"India","city":"Chennai"},

    {"user_id":"U0051","device_type":"Mobile","country":"Italy","city":"Rome"},
    {"user_id":"U0052","device_type":"Desktop","country":"Italy","city":"Milan"},
    {"user_id":"U0053","device_type":"Tablet","country":"Italy","city":"Naples"},
    {"user_id":"U0054","device_type":"Mobile","country":"Italy","city":"Turin"},
    {"user_id":"U0055","device_type":"Desktop","country":"Italy","city":"Florence"},

    {"user_id":"U0056","device_type":"Mobile","country":"Netherlands","city":"Amsterdam"},
    {"user_id":"U0057","device_type":"Desktop","country":"Netherlands","city":"Rotterdam"},
    {"user_id":"U0058","device_type":"Tablet","country":"Netherlands","city":"Utrecht"},
    {"user_id":"U0059","device_type":"Mobile","country":"Netherlands","city":"The Hague"},
    {"user_id":"U0060","device_type":"Desktop","country":"Netherlands","city":"Eindhoven"},

    {"user_id":"U0061","device_type":"Mobile","country":"Mexico","city":"Mexico City"},
    {"user_id":"U0062","device_type":"Desktop","country":"Mexico","city":"Guadalajara"},
    {"user_id":"U0063","device_type":"Tablet","country":"Mexico","city":"Monterrey"},
    {"user_id":"U0064","device_type":"Mobile","country":"Mexico","city":"Puebla"},
    {"user_id":"U0065","device_type":"Desktop","country":"Mexico","city":"Tijuana"},

    {"user_id":"U0066","device_type":"Mobile","country":"South Korea","city":"Seoul"},
    {"user_id":"U0067","device_type":"Desktop","country":"South Korea","city":"Busan"},
    {"user_id":"U0068","device_type":"Tablet","country":"South Korea","city":"Incheon"},
    {"user_id":"U0069","device_type":"Mobile","country":"South Korea","city":"Daegu"},
    {"user_id":"U0070","device_type":"Desktop","country":"South Korea","city":"Daejeon"},

    {"user_id":"U0071","device_type":"Mobile","country":"Sweden","city":"Stockholm"},
    {"user_id":"U0072","device_type":"Desktop","country":"Sweden","city":"Gothenburg"},
    {"user_id":"U0073","device_type":"Tablet","country":"Sweden","city":"Malmo"},
    {"user_id":"U0074","device_type":"Mobile","country":"Sweden","city":"Uppsala"},
    {"user_id":"U0075","device_type":"Desktop","country":"Sweden","city":"Vasteras"}
]

def get_random_user():
    random_user = random.choice(users)
    return random_user