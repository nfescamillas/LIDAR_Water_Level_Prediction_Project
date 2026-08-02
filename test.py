import requests

url = 'http://localhost:9696/predict'

data ={'ir_value':51.0, 
        'ir_strength':4839.0, 
        'us_value':49.8730, 
        'acc_x':1.024, 
        'acc_y':0.152, 
        'acc_z':2.044,
       'gyr_acc_x':-0.003662, 
        'gyr_acc_y':0.970947, 
        'gyr_acc_z':-0.145264, 
        'gyr_x':-0.465649, 
        'gyr_y':0.503817, 
        'gyr_z':-0.267176,
       'angle':0.0,
        'turbid' :0}


response = requests.post(url, json=data)
predictions = response.json()
print(predictions)       