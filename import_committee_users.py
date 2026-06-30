from database.db import db
from database.user import User

users_data = [
    {
        'cpf': '46732',
        'username': 'SATISH KR. MEENA',
        'designation': 'General Manager',
        'department': 'Chemistry',
        'section': 'Chemistry'
    },
    {
        'cpf': '46800',
        'username': 'NAND KISHORE',
        'designation': 'General Manager',
        'department': 'Chemistry',
        'section': 'Chemistry'
    },
    {
        'cpf': '46828',
        'username': 'NEMANI RAMA KRISHNA',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '46845',
        'username': 'BINOD KUMAR SINGH',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '46872',
        'username': 'ANIL KUMAR NIRALA',
        'designation': 'General Manager',
        'department': 'Geology',
        'section': 'Geology'
    },
    {
        'cpf': '46873',
        'username': 'RAKESH KUMAR',
        'designation': 'General Manager',
        'department': 'Geology',
        'section': 'Geology'
    },
    {
        'cpf': '46880',
        'username': 'RAGHUNATH NARAYANRAO KARGAONKAR',
        'designation': 'General Manager',
        'department': 'Geology',
        'section': 'Geology'
    },
    {
        'cpf': '55080',
        'username': 'RITWIK DAS',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '59220',
        'username': 'TILAK RAM JOSHI',
        'designation': 'General Manager',
        'department': 'HR',
        'section': 'HR'
    },
    {
        'cpf': '67819',
        'username': 'HARSHADKUMAR JOITARAM PARMAR',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '70481',
        'username': 'SABITA SURENDRA KAMBLI',
        'designation': 'General Manager',
        'department': 'Electronics & Telecom',
        'section': 'Electronics & Telecom'
    },
    {
        'cpf': '70486',
        'username': 'SURENDRA BHAURAO KAMBLI',
        'designation': 'General Manager',
        'department': 'Electronics & Telecom',
        'section': 'Electronics & Telecom'
    },
    {
        'cpf': '70545',
        'username': 'ANIL THAPLIYAL',
        'designation': 'General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '71900',
        'username': 'DEVENDRA KUMAR',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '72315',
        'username': 'LAKHYA HEERA RAJKHOWA',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '72461',
        'username': 'GAUTAM KUMAR NARAN BHAI PATEL',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '72596',
        'username': 'NIKHIL HARI KRISHNA PANCHAL',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '73536',
        'username': 'K REGURAMAN',
        'designation': 'General Manager',
        'department': 'Drilling',
        'section': 'Drilling'
    },
    {
        'cpf': '76345',
        'username': 'DALJIT SINGH',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '76823',
        'username': 'RAJEEV PEGU',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '76928',
        'username': 'SURESH KUMAR N. LAKUM',
        'designation': 'General Manager',
        'department': 'Civil',
        'section': 'Civil'
    },
    {
        'cpf': '77029',
        'username': 'KUDAL PURAKKAL RAMACHANDRAN',
        'designation': 'General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '78086',
        'username': 'ASHISH MISHRA',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '78142',
        'username': 'SUNIL KUMAR GUPTA',
        'designation': 'General Manager',
        'department': 'Chemistry',
        'section': 'Chemistry'
    },
    {
        'cpf': '78463',
        'username': 'CHINTHABATHINI SUDHAKAR',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '78496',
        'username': 'KOCHER LAKOTA VENKATA SUBBARAO',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '78625',
        'username': 'RAJIB KUMAR BORA',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '78668',
        'username': 'ARUN KUMAR MUNDA',
        'designation': 'Chief General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '79495',
        'username': 'GOVIND PRAKASH',
        'designation': 'General Manager',
        'department': 'Supply Chain Management',
        'section': 'Supply Chain Management'
    },
    {
        'cpf': '79651',
        'username': 'DIXIT KUMAR P DESAI',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '80503',
        'username': 'ANIL KUMAR SHRIVASTAVA',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '80515',
        'username': 'HARSH DHINGRA',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '81703',
        'username': 'PRONOB JYOTI BURAGOHAIN',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '81788',
        'username': 'RANJEET KONWER',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '81811',
        'username': 'PIJUSH VERGHESE SANGMA',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '82065',
        'username': 'BHUSHAN MANOHAR RAO THUL',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '82072',
        'username': 'JAGDISH KUMAR MEENA',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '82155',
        'username': 'LOKANATH MAHALI',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '82158',
        'username': 'OM PRAKASH',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '82234',
        'username': 'ANJAN KUMAR DEB',
        'designation': 'General Manager',
        'department': 'Instrumentation',
        'section': 'Instrumentation'
    },
    {
        'cpf': '82238',
        'username': 'YOGESH MAGANLAL PARMAR',
        'designation': 'General Manager',
        'department': 'Instrumentation',
        'section': 'Instrumentation'
    },
    {
        'cpf': '82316',
        'username': 'SATISH KUMAR',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '82440',
        'username': 'RAKESH KUMAR MUNDA',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '82480',
        'username': 'KIRAN BALA RATHI',
        'designation': 'General Manager',
        'department': 'Chemistry',
        'section': 'Chemistry'
    },
    {
        'cpf': '82489',
        'username': 'CHRISTINUS EKKA',
        'designation': 'General Manager',
        'department': 'Programming',
        'section': 'Programming'
    },
    {
        'cpf': '83121',
        'username': 'NIKUNJA DATTA BARUAH',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '83262',
        'username': 'SUKESH DEB BARMA',
        'designation': 'Chief General Manager',
        'department': 'Electronics & Telecom',
        'section': 'Electronics & Telecom'
    },
    {
        'cpf': '83808',
        'username': 'DHANESH ZINABHAI RATHOD',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '84351',
        'username': 'GIRIDHAR GOPAL',
        'designation': 'General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '91774',
        'username': 'PRABHASH GHOSH',
        'designation': 'General Manager',
        'department': 'Programming',
        'section': 'Programming'
    },
    {
        'cpf': '93168',
        'username': 'RAMAN KUMAR SINGH',
        'designation': 'General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '94179',
        'username': 'RAKESH SURYAVANSHI',
        'designation': 'General Manager',
        'department': 'Instrumentation',
        'section': 'Instrumentation'
    },
    {
        'cpf': '94214',
        'username': 'TANMOY KUMAR SHIT',
        'designation': 'General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '94216',
        'username': 'RATHOD GIRISH KUMAR',
        'designation': 'General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '94437',
        'username': 'DARSHAN KUMAR NEMA',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '94456',
        'username': 'SANU DAMODARAN',
        'designation': 'General Manager',
        'department': 'Geophysics-Wells',
        'section': 'Geophysics-Wells'
    },
    {
        'cpf': '94458',
        'username': 'PARAMA NAND',
        'designation': 'General Manager',
        'department': 'Geophysics-Wells',
        'section': 'Geophysics-Wells'
    },
    {
        'cpf': '94476',
        'username': 'DEBABRATA MOHAPATRA',
        'designation': 'General Manager',
        'department': 'Drilling',
        'section': 'Drilling'
    },
    {
        'cpf': '94503',
        'username': 'MRITUNJAY KUMAR',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '94548',
        'username': 'SUJIT KUMAR BISWAS',
        'designation': 'General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '95605',
        'username': 'AVDHESH SINGH',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '95606',
        'username': 'SUDHIR KUMAR SINGH',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '95633',
        'username': 'MANOJ KUMAR OJHA',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '95637',
        'username': 'RAJENDRA KUMAR MEENA',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '95651',
        'username': 'DHEERAJ SONI',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '95652',
        'username': 'AMIT RANJAN',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '95675',
        'username': 'ASHWANI KUMAR',
        'designation': 'General Manager',
        'department': 'Drilling',
        'section': 'Drilling'
    },
    {
        'cpf': '95743',
        'username': 'JITENDER CHAUDHARY',
        'designation': 'General Manager',
        'department': 'Instrumentation',
        'section': 'Instrumentation'
    },
    {
        'cpf': '95759',
        'username': 'ANIP CHHANUBHAI HALPATI',
        'designation': 'General Manager',
        'department': 'Electronics & Telecom',
        'section': 'Electronics & Telecom'
    },
    {
        'cpf': '95766',
        'username': 'MOSURU PANCHA MUKESWARA RAO',
        'designation': 'General Manager',
        'department': 'Drilling',
        'section': 'Drilling'
    },
    {
        'cpf': '95798',
        'username': 'PARAS MISHRA',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '95807',
        'username': 'BRAJA SANTOSH PRASAD DASH',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '95809',
        'username': 'SARVAN KUMAR',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '95833',
        'username': 'HANS KUMAR',
        'designation': 'General Manager',
        'department': 'Electronics & Telecom',
        'section': 'Electronics & Telecom'
    },
    {
        'cpf': '95842',
        'username': 'ASHISH MAHENDRU',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '95843',
        'username': 'DIPAK MEDAK',
        'designation': 'General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '96008',
        'username': 'KAILASH CHAND BHAHADA',
        'designation': 'General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '96438',
        'username': 'RAHUL PRAKASH CHANDRA SHARMA',
        'designation': 'General Manager',
        'department': 'Instrumentation',
        'section': 'Instrumentation'
    },
    {
        'cpf': '96490',
        'username': 'AVINAV KUMAR',
        'designation': 'General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '96886',
        'username': 'PAWAN KUMAR JHA',
        'designation': 'General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '71582',
        'username': 'MADHUP KUMAR DUBEY',
        'designation': 'Chief General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '78517',
        'username': 'ARUN KUMAR GUPTA',
        'designation': 'Chief General Manager',
        'department': 'Electronics & Telecom',
        'section': 'Electronics & Telecom'
    },
    {
        'cpf': '48492',
        'username': 'AWADHESH PRASAD',
        'designation': 'Chief General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '94326',
        'username': 'TAIYEB BELAL HASHMI',
        'designation': 'Chief General Manager',
        'department': 'HR',
        'section': 'HR'
    },
    {
        'cpf': '82433',
        'username': 'S. RAVI KUMAR',
        'designation': 'Chief General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '78218',
        'username': 'RAJESH KUMAR',
        'designation': 'Chief General Manager',
        'department': 'Geophysics-Wells',
        'section': 'Geophysics-Wells'
    },
    {
        'cpf': '68381',
        'username': 'NEERAJ AGARWAL',
        'designation': 'Chief General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '78491',
        'username': 'HARESH VASUDEV KARAMCHANDANI',
        'designation': 'Chief General Manager',
        'department': 'Supply Chain Management',
        'section': 'Supply Chain Management'
    },
    {
        'cpf': '82298',
        'username': 'HIMANSHU KUMAR',
        'designation': 'Chief General Manager',
        'department': 'Drilling',
        'section': 'Drilling'
    },
    {
        'cpf': '76351',
        'username': 'KHANINDRA DAS',
        'designation': 'Chief General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '81636',
        'username': 'KASTURI KAR',
        'designation': 'Chief General Manager',
        'department': 'Electrical',
        'section': 'Electrical'
    },
    {
        'cpf': '82366',
        'username': 'HIMANSHU RANJAN PANDEY',
        'designation': 'Chief General Manager',
        'department': 'Mechanical',
        'section': 'Mechanical'
    },
    {
        'cpf': '94222',
        'username': 'SILADITYA SARKAR',
        'designation': 'Chief General Manager',
        'department': 'Programming',
        'section': 'Programming'
    },
    {
        'cpf': '78360',
        'username': 'PANKAJ NIRBHAYA',
        'designation': 'Chief General Manager',
        'department': 'C & M',
        'section': 'C & M'
    },
    {
        'cpf': '78295',
        'username': 'SUNIL KUMAR',
        'designation': 'Chief General Manager',
        'department': 'Chemistry',
        'section': 'Chemistry'
    },
    {
        'cpf': '94507',
        'username': 'GOPAL SHANKAR',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '71546',
        'username': 'ANURUP DAS',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '82051',
        'username': 'HEMENDRA KUMAR',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '70284',
        'username': 'VIKAS SHARMA',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '70278',
        'username': 'BIPIN BIHARI MISHRA',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '66995',
        'username': 'VINOD PRASAD',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '83208',
        'username': 'SIMANTA HAZARIKA',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '81662',
        'username': 'AMARENDRA KUMAR GUPTA',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '82206',
        'username': 'VIKRAM GUPTA',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '67523',
        'username': 'SAJID KAMAL',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '78270',
        'username': 'VISHESH PUSHKAR',
        'designation': 'Chief General Manager',
        'department': 'Chemistry',
        'section': 'Chemistry'
    },
    {
        'cpf': '81590',
        'username': 'DILIP KUMAR SARMA',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '82175',
        'username': 'KAMLESH B VANIKAR',
        'designation': 'Chief General Manager',
        'department': 'Environment',
        'section': 'Environment'
    },
    {
        'cpf': '94522',
        'username': 'PRABHAT RANJAN',
        'designation': 'Chief General Manager',
        'department': 'Production',
        'section': 'Production'
    },
    {
        'cpf': '82123',
        'username': 'PRATIMA GUPTA',
        'designation': 'Chief General Manager',
        'department': 'Maths',
        'section': 'Maths'
    },
    {
        'cpf': '70451',
        'username': 'RAKESH KAPUR',
        'designation': 'Chief General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
    {
        'cpf': '79539',
        'username': 'ATIQ AHMED',
        'designation': 'Chief General Manager',
        'department': 'Geology',
        'section': 'Geology'
    },
    {
        'cpf': '94103',
        'username': 'BINAY RAM',
        'designation': 'Chief General Manager',
        'department': 'Reservoir',
        'section': 'Reservoir'
    },
]

for data in users_data:
    if User.query.filter_by(cpf_number=data['cpf']).first():
        continue
    user = User(
        cpf_number=data['cpf'],
        username=data['username'],
        designation=data['designation'],
        department=data['department'],
        section=data['section'],
        role='Committee',
        email=None,
        mobile=None,
        is_active=True,
        first_login=True
    )
    user.set_password('ongc123')
    db.session.add(user)

db.session.commit()
print('Committee users imported successfully.')