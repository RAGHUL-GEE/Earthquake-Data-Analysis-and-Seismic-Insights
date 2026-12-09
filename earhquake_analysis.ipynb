{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "19c5212b",
   "metadata": {},
   "source": [
    "###Global Seismic Trends: Data-Driven Earthquake Insights."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 67,
   "id": "975373cd",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: pandas in c:\\Users\\JANAASHA\\AppData\\Local\\Programs\\Python\\Python314\\Lib\\site-packages (3.0.6)\n",
      "Requirement already satisfied: numpy>=2.3.3 in c:\\Users\\JANAASHA\\AppData\\Local\\Programs\\Python\\Python314\\Lib\\site-packages (from pandas) (2.5.3)\n",
      "Requirement already satisfied: python-dateutil>=2.8.2 in C:\\Users\\JANAASHA\\AppData\\Roaming\\Python\\Python314\\site-packages (from pandas) (2.9.0.post0)\n",
      "Requirement already satisfied: tzdata in c:\\Users\\JANAASHA\\AppData\\Local\\Programs\\Python\\Python314\\Lib\\site-packages (from pandas) (2026.4)\n",
      "Requirement already satisfied: six>=1.5 in C:\\Users\\JANAASHA\\AppData\\Roaming\\Python\\Python314\\site-packages (from python-dateutil>=2.8.2->pandas) (1.17.0)\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "\n",
      "[notice] A new release of pip is available: 26.2.1 -> 26.3\n",
      "[notice] To update, run: python.exe -m pip install --upgrade pip\n"
     ]
    }
   ],
   "source": [
    "!pip install pandas"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 68,
   "id": "0601e8b8",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Rows: 124787\n",
      "Columns: 26\n",
      "           id                    time                 updated  latitude  \\\n",
      "0  us6000ddi8 2021-01-31 23:20:49.923 2021-04-16 19:02:44.040  -31.7493   \n",
      "1  us6000dev6 2021-01-31 23:08:17.161 2021-04-16 19:03:47.040  -15.4902   \n",
      "2  us6000dev5 2021-01-31 22:54:19.760 2021-04-16 19:03:47.040   19.7529   \n",
      "3  us6000ddhs 2021-01-31 22:06:00.832 2021-04-16 19:02:43.040   28.1524   \n",
      "4  us6000dev4 2021-01-31 21:51:14.016 2021-04-16 19:03:46.040   71.3212   \n",
      "\n",
      "   longitude  depth_km  mag magType  \\\n",
      "0   -68.9337     17.27  4.7     mwr   \n",
      "1  -177.2052    426.71  4.1      mb   \n",
      "2   121.3159     46.73  4.7      mb   \n",
      "3    57.2570     10.00  4.9      mb   \n",
      "4    -3.7578     10.00  4.0      mb   \n",
      "\n",
      "                                               place    status  ...  net  \\\n",
      "0        29 km SW of Villa Basilio Nievas, Argentina  reviewed  ...   us   \n",
      "1                                        Fiji region  reviewed  ...   us   \n",
      "2                    103 km SW of Basco, Philippines  reviewed  ...   us   \n",
      "3                            114 km N of M?n?b, Iran  reviewed  ...   us   \n",
      "4  184 km ENE of Olonkinbyen, Svalbard and Jan Mayen  reviewed  ...   us   \n",
      "\n",
      "       code           ids  sources                                   types  \\\n",
      "0  6000ddi8  ,us6000ddi8,     ,us,  ,dyfi,moment-tensor,origin,phase-data,   \n",
      "1  6000dev6  ,us6000dev6,     ,us,                     ,origin,phase-data,   \n",
      "2  6000dev5  ,us6000dev5,     ,us,                     ,origin,phase-data,   \n",
      "3  6000ddhs  ,us6000ddhs,     ,us,                     ,origin,phase-data,   \n",
      "4  6000dev4  ,us6000dev4,     ,us,                     ,origin,phase-data,   \n",
      "\n",
      "   nst   dmin   rms    gap        type  \n",
      "0  NaN  0.294  0.82   42.0  earthquake  \n",
      "1  NaN  1.471  0.29   64.0  earthquake  \n",
      "2  NaN  3.057  0.69  106.0  earthquake  \n",
      "3  NaN  3.330  0.61   71.0  earthquake  \n",
      "4  NaN  6.023  0.50   65.0  earthquake  \n",
      "\n",
      "[5 rows x 26 columns]\n"
     ]
    }
   ],
   "source": [
    "import requests\n",
    "import pandas as pd\n",
    "from datetime import datetime\n",
    "\n",
    "url = \"https://earthquake.usgs.gov/fdsnws/event/1/query\"\n",
    "all_records = []\n",
    "\n",
    "start_year = datetime.now().year - 5  \n",
    "end_year = datetime.now().year\n",
    "\n",
    "for year in range(start_year, end_year + 1):\n",
    "\n",
    "    for month in range(1, 13):\n",
    "\n",
    "        start_date = f\"{year}-{month:02d}-01\"\n",
    "\n",
    "        if month == 12:\n",
    "            end_date = f\"{year + 1}-01-01\"\n",
    "        else:\n",
    "            end_date = f\"{year}-{month + 1:02d}-01\"\n",
    "\n",
    "        params = {\n",
    "            \"format\": \"geojson\",\n",
    "            \"starttime\": start_date,\n",
    "            \"endtime\": end_date,\n",
    "            \"minmagnitude\": 3\n",
    "        }\n",
    "\n",
    "        response = requests.get(url, params=params)\n",
    "\n",
    "        if response.status_code != 200:\n",
    "            print(f\"Failed for {start_date}: {response.text[:200]}\")\n",
    "            continue\n",
    "\n",
    "        try:\n",
    "            data = response.json()\n",
    "        except Exception as e:\n",
    "            print(f\"JSON error for {start_date}: {e}\")\n",
    "            continue\n",
    "\n",
    "        for f in data[\"features\"]:\n",
    "            p = f[\"properties\"]\n",
    "            g = f[\"geometry\"][\"coordinates\"]\n",
    "\n",
    "            all_records.append({\n",
    "                \"id\": f.get(\"id\"),\n",
    "                \"time\": pd.to_datetime(p.get(\"time\"), unit=\"ms\"),\n",
    "                \"updated\": pd.to_datetime(p.get(\"updated\"), unit=\"ms\"),\n",
    "                \"latitude\": g[1] if g else None,\n",
    "                \"longitude\": g[0] if g else None,\n",
    "                \"depth_km\": g[2] if g else None,\n",
    "                \"mag\": p.get(\"mag\"),\n",
    "                \"magType\": p.get(\"magType\"),\n",
    "                \"place\": p.get(\"place\"),\n",
    "                \"status\": p.get(\"status\"),\n",
    "                \"tsunami\": p.get(\"tsunami\"),\n",
    "                \"alert\": p.get(\"alert\"),\n",
    "                \"felt\": p.get(\"felt\"),\n",
    "                \"cdi\": p.get(\"cdi\"),\n",
    "                \"mmi\": p.get(\"mmi\"),\n",
    "                \"sig\": p.get(\"sig\"),\n",
    "                \"net\": p.get(\"net\"),\n",
    "                \"code\": p.get(\"code\"),\n",
    "                \"ids\": p.get(\"ids\"),\n",
    "                \"sources\": p.get(\"sources\"),\n",
    "                \"types\": p.get(\"types\"),\n",
    "                \"nst\": p.get(\"nst\"),\n",
    "                \"dmin\": p.get(\"dmin\"),\n",
    "                \"rms\": p.get(\"rms\"),\n",
    "                \"gap\": p.get(\"gap\"),\n",
    "                \"type\": p.get(\"type\")\n",
    "            })\n",
    "\n",
    "df = pd.DataFrame(all_records)\n",
    "\n",
    "print(\"Rows:\", df.shape[0])\n",
    "print(\"Columns:\", df.shape[1])\n",
    "print(df.head())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 69,
   "id": "3e82c62f",
   "metadata": {},
   "outputs": [],
   "source": [
    "df.to_csv(\"earthquake_data.csv\",index = False)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 70,
   "id": "af63fe58",
   "metadata": {},
   "outputs": [],
   "source": [
    "df = pd.read_csv(\"earthquake_data.csv\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 71,
   "id": "a10f43d1",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>id</th>\n",
       "      <th>time</th>\n",
       "      <th>updated</th>\n",
       "      <th>latitude</th>\n",
       "      <th>longitude</th>\n",
       "      <th>depth_km</th>\n",
       "      <th>mag</th>\n",
       "      <th>magType</th>\n",
       "      <th>place</th>\n",
       "      <th>status</th>\n",
       "      <th>...</th>\n",
       "      <th>net</th>\n",
       "      <th>code</th>\n",
       "      <th>ids</th>\n",
       "      <th>sources</th>\n",
       "      <th>types</th>\n",
       "      <th>nst</th>\n",
       "      <th>dmin</th>\n",
       "      <th>rms</th>\n",
       "      <th>gap</th>\n",
       "      <th>type</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>us6000ddi8</td>\n",
       "      <td>2021-01-31 23:20:49.923</td>\n",
       "      <td>2021-04-16 19:02:44.040</td>\n",
       "      <td>-31.7493</td>\n",
       "      <td>-68.9337</td>\n",
       "      <td>17.27</td>\n",
       "      <td>4.7</td>\n",
       "      <td>mwr</td>\n",
       "      <td>29 km SW of Villa Basilio Nievas, Argentina</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>us</td>\n",
       "      <td>6000ddi8</td>\n",
       "      <td>,us6000ddi8,</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,dyfi,moment-tensor,origin,phase-data,</td>\n",
       "      <td>NaN</td>\n",
       "      <td>0.294</td>\n",
       "      <td>0.82</td>\n",
       "      <td>42.0</td>\n",
       "      <td>earthquake</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>us6000dev6</td>\n",
       "      <td>2021-01-31 23:08:17.161</td>\n",
       "      <td>2021-04-16 19:03:47.040</td>\n",
       "      <td>-15.4902</td>\n",
       "      <td>-177.2052</td>\n",
       "      <td>426.71</td>\n",
       "      <td>4.1</td>\n",
       "      <td>mb</td>\n",
       "      <td>Fiji region</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>us</td>\n",
       "      <td>6000dev6</td>\n",
       "      <td>,us6000dev6,</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,origin,phase-data,</td>\n",
       "      <td>NaN</td>\n",
       "      <td>1.471</td>\n",
       "      <td>0.29</td>\n",
       "      <td>64.0</td>\n",
       "      <td>earthquake</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>us6000dev5</td>\n",
       "      <td>2021-01-31 22:54:19.760</td>\n",
       "      <td>2021-04-16 19:03:47.040</td>\n",
       "      <td>19.7529</td>\n",
       "      <td>121.3159</td>\n",
       "      <td>46.73</td>\n",
       "      <td>4.7</td>\n",
       "      <td>mb</td>\n",
       "      <td>103 km SW of Basco, Philippines</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>us</td>\n",
       "      <td>6000dev5</td>\n",
       "      <td>,us6000dev5,</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,origin,phase-data,</td>\n",
       "      <td>NaN</td>\n",
       "      <td>3.057</td>\n",
       "      <td>0.69</td>\n",
       "      <td>106.0</td>\n",
       "      <td>earthquake</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>us6000ddhs</td>\n",
       "      <td>2021-01-31 22:06:00.832</td>\n",
       "      <td>2021-04-16 19:02:43.040</td>\n",
       "      <td>28.1524</td>\n",
       "      <td>57.2570</td>\n",
       "      <td>10.00</td>\n",
       "      <td>4.9</td>\n",
       "      <td>mb</td>\n",
       "      <td>114 km N of M?n?b, Iran</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>us</td>\n",
       "      <td>6000ddhs</td>\n",
       "      <td>,us6000ddhs,</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,origin,phase-data,</td>\n",
       "      <td>NaN</td>\n",
       "      <td>3.330</td>\n",
       "      <td>0.61</td>\n",
       "      <td>71.0</td>\n",
       "      <td>earthquake</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>us6000dev4</td>\n",
       "      <td>2021-01-31 21:51:14.016</td>\n",
       "      <td>2021-04-16 19:03:46.040</td>\n",
       "      <td>71.3212</td>\n",
       "      <td>-3.7578</td>\n",
       "      <td>10.00</td>\n",
       "      <td>4.0</td>\n",
       "      <td>mb</td>\n",
       "      <td>184 km ENE of Olonkinbyen, Svalbard and Jan Mayen</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>us</td>\n",
       "      <td>6000dev4</td>\n",
       "      <td>,us6000dev4,</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,origin,phase-data,</td>\n",
       "      <td>NaN</td>\n",
       "      <td>6.023</td>\n",
       "      <td>0.50</td>\n",
       "      <td>65.0</td>\n",
       "      <td>earthquake</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "<p>5 rows × 26 columns</p>\n",
       "</div>"
      ],
      "text/plain": [
       "           id                     time                  updated  latitude  \\\n",
       "0  us6000ddi8  2021-01-31 23:20:49.923  2021-04-16 19:02:44.040  -31.7493   \n",
       "1  us6000dev6  2021-01-31 23:08:17.161  2021-04-16 19:03:47.040  -15.4902   \n",
       "2  us6000dev5  2021-01-31 22:54:19.760  2021-04-16 19:03:47.040   19.7529   \n",
       "3  us6000ddhs  2021-01-31 22:06:00.832  2021-04-16 19:02:43.040   28.1524   \n",
       "4  us6000dev4  2021-01-31 21:51:14.016  2021-04-16 19:03:46.040   71.3212   \n",
       "\n",
       "   longitude  depth_km  mag magType  \\\n",
       "0   -68.9337     17.27  4.7     mwr   \n",
       "1  -177.2052    426.71  4.1      mb   \n",
       "2   121.3159     46.73  4.7      mb   \n",
       "3    57.2570     10.00  4.9      mb   \n",
       "4    -3.7578     10.00  4.0      mb   \n",
       "\n",
       "                                               place    status  ...  net  \\\n",
       "0        29 km SW of Villa Basilio Nievas, Argentina  reviewed  ...   us   \n",
       "1                                        Fiji region  reviewed  ...   us   \n",
       "2                    103 km SW of Basco, Philippines  reviewed  ...   us   \n",
       "3                            114 km N of M?n?b, Iran  reviewed  ...   us   \n",
       "4  184 km ENE of Olonkinbyen, Svalbard and Jan Mayen  reviewed  ...   us   \n",
       "\n",
       "       code           ids  sources                                   types  \\\n",
       "0  6000ddi8  ,us6000ddi8,     ,us,  ,dyfi,moment-tensor,origin,phase-data,   \n",
       "1  6000dev6  ,us6000dev6,     ,us,                     ,origin,phase-data,   \n",
       "2  6000dev5  ,us6000dev5,     ,us,                     ,origin,phase-data,   \n",
       "3  6000ddhs  ,us6000ddhs,     ,us,                     ,origin,phase-data,   \n",
       "4  6000dev4  ,us6000dev4,     ,us,                     ,origin,phase-data,   \n",
       "\n",
       "   nst   dmin   rms    gap        type  \n",
       "0  NaN  0.294  0.82   42.0  earthquake  \n",
       "1  NaN  1.471  0.29   64.0  earthquake  \n",
       "2  NaN  3.057  0.69  106.0  earthquake  \n",
       "3  NaN  3.330  0.61   71.0  earthquake  \n",
       "4  NaN  6.023  0.50   65.0  earthquake  \n",
       "\n",
       "[5 rows x 26 columns]"
      ]
     },
     "execution_count": 71,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 72,
   "id": "558480f0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "number of rows: 124787\n",
      "number of columns; 26\n"
     ]
    }
   ],
   "source": [
    "print(\"number of rows:\", df.shape[0])\n",
    "print(\"number of columns;\", df.shape[1])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 73,
   "id": "84a58ad5",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Index(['id', 'time', 'updated', 'latitude', 'longitude', 'depth_km', 'mag',\n",
      "       'magType', 'place', 'status', 'tsunami', 'alert', 'felt', 'cdi', 'mmi',\n",
      "       'sig', 'net', 'code', 'ids', 'sources', 'types', 'nst', 'dmin', 'rms',\n",
      "       'gap', 'type'],\n",
      "      dtype='str')\n"
     ]
    }
   ],
   "source": [
    "print(df.columns)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 74,
   "id": "ec9a257c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'pandas.DataFrame'>\n",
      "RangeIndex: 124787 entries, 0 to 124786\n",
      "Data columns (total 26 columns):\n",
      " #   Column     Non-Null Count   Dtype  \n",
      "---  ------     --------------   -----  \n",
      " 0   id         124787 non-null  str    \n",
      " 1   time       124787 non-null  str    \n",
      " 2   updated    124787 non-null  str    \n",
      " 3   latitude   124787 non-null  float64\n",
      " 4   longitude  124787 non-null  float64\n",
      " 5   depth_km   124787 non-null  float64\n",
      " 6   mag        124787 non-null  float64\n",
      " 7   magType    124787 non-null  str    \n",
      " 8   place      124786 non-null  str    \n",
      " 9   status     124787 non-null  str    \n",
      " 10  tsunami    124787 non-null  int64  \n",
      " 11  alert      5085 non-null    str    \n",
      " 12  felt       18785 non-null   float64\n",
      " 13  cdi        18785 non-null   float64\n",
      " 14  mmi        11361 non-null   float64\n",
      " 15  sig        124787 non-null  int64  \n",
      " 16  net        124787 non-null  str    \n",
      " 17  code       124787 non-null  str    \n",
      " 18  ids        124787 non-null  str    \n",
      " 19  sources    124787 non-null  str    \n",
      " 20  types      124787 non-null  str    \n",
      " 21  nst        97025 non-null   float64\n",
      " 22  dmin       120808 non-null  float64\n",
      " 23  rms        124768 non-null  float64\n",
      " 24  gap        121762 non-null  float64\n",
      " 25  type       124787 non-null  str    \n",
      "dtypes: float64(11), int64(2), str(13)\n",
      "memory usage: 44.0 MB\n"
     ]
    }
   ],
   "source": [
    "df.info()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 75,
   "id": "d87e7637",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>latitude</th>\n",
       "      <th>longitude</th>\n",
       "      <th>depth_km</th>\n",
       "      <th>mag</th>\n",
       "      <th>tsunami</th>\n",
       "      <th>felt</th>\n",
       "      <th>cdi</th>\n",
       "      <th>mmi</th>\n",
       "      <th>sig</th>\n",
       "      <th>nst</th>\n",
       "      <th>dmin</th>\n",
       "      <th>rms</th>\n",
       "      <th>gap</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>count</th>\n",
       "      <td>124787.000000</td>\n",
       "      <td>124787.000000</td>\n",
       "      <td>124787.000000</td>\n",
       "      <td>124787.000000</td>\n",
       "      <td>124787.000000</td>\n",
       "      <td>18785.000000</td>\n",
       "      <td>18785.000000</td>\n",
       "      <td>11361.000000</td>\n",
       "      <td>124787.000000</td>\n",
       "      <td>97025.000000</td>\n",
       "      <td>120808.000000</td>\n",
       "      <td>124768.000000</td>\n",
       "      <td>121762.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>mean</th>\n",
       "      <td>12.304269</td>\n",
       "      <td>8.860714</td>\n",
       "      <td>71.081950</td>\n",
       "      <td>4.255301</td>\n",
       "      <td>0.005594</td>\n",
       "      <td>99.256588</td>\n",
       "      <td>3.203513</td>\n",
       "      <td>3.226575</td>\n",
       "      <td>287.396139</td>\n",
       "      <td>45.385663</td>\n",
       "      <td>3.204956</td>\n",
       "      <td>0.661795</td>\n",
       "      <td>123.193362</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>std</th>\n",
       "      <td>31.887473</td>\n",
       "      <td>129.250823</td>\n",
       "      <td>122.615845</td>\n",
       "      <td>0.611767</td>\n",
       "      <td>0.074581</td>\n",
       "      <td>1668.624437</td>\n",
       "      <td>1.491801</td>\n",
       "      <td>1.599891</td>\n",
       "      <td>91.838854</td>\n",
       "      <td>39.526695</td>\n",
       "      <td>4.477518</td>\n",
       "      <td>0.259581</td>\n",
       "      <td>62.820818</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>min</th>\n",
       "      <td>-84.493200</td>\n",
       "      <td>-179.999700</td>\n",
       "      <td>-3.740000</td>\n",
       "      <td>3.000000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>138.000000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>8.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>25%</th>\n",
       "      <td>-13.928550</td>\n",
       "      <td>-110.420700</td>\n",
       "      <td>10.000000</td>\n",
       "      <td>4.000000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>1.000000</td>\n",
       "      <td>2.000000</td>\n",
       "      <td>2.295000</td>\n",
       "      <td>246.000000</td>\n",
       "      <td>20.000000</td>\n",
       "      <td>0.837000</td>\n",
       "      <td>0.490000</td>\n",
       "      <td>76.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>50%</th>\n",
       "      <td>14.628300</td>\n",
       "      <td>25.794200</td>\n",
       "      <td>20.280000</td>\n",
       "      <td>4.300000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>3.000000</td>\n",
       "      <td>3.100000</td>\n",
       "      <td>3.341000</td>\n",
       "      <td>284.000000</td>\n",
       "      <td>32.000000</td>\n",
       "      <td>1.823000</td>\n",
       "      <td>0.660000</td>\n",
       "      <td>114.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>75%</th>\n",
       "      <td>39.310050</td>\n",
       "      <td>131.405300</td>\n",
       "      <td>70.157000</td>\n",
       "      <td>4.600000</td>\n",
       "      <td>0.000000</td>\n",
       "      <td>10.000000</td>\n",
       "      <td>4.100000</td>\n",
       "      <td>4.095000</td>\n",
       "      <td>326.000000</td>\n",
       "      <td>56.000000</td>\n",
       "      <td>3.754000</td>\n",
       "      <td>0.830000</td>\n",
       "      <td>157.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>max</th>\n",
       "      <td>87.375200</td>\n",
       "      <td>179.999400</td>\n",
       "      <td>683.578000</td>\n",
       "      <td>8.800000</td>\n",
       "      <td>1.000000</td>\n",
       "      <td>184675.000000</td>\n",
       "      <td>9.100000</td>\n",
       "      <td>9.953000</td>\n",
       "      <td>2910.000000</td>\n",
       "      <td>619.000000</td>\n",
       "      <td>62.558000</td>\n",
       "      <td>3.900000</td>\n",
       "      <td>359.000000</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "            latitude      longitude       depth_km            mag  \\\n",
       "count  124787.000000  124787.000000  124787.000000  124787.000000   \n",
       "mean       12.304269       8.860714      71.081950       4.255301   \n",
       "std        31.887473     129.250823     122.615845       0.611767   \n",
       "min       -84.493200    -179.999700      -3.740000       3.000000   \n",
       "25%       -13.928550    -110.420700      10.000000       4.000000   \n",
       "50%        14.628300      25.794200      20.280000       4.300000   \n",
       "75%        39.310050     131.405300      70.157000       4.600000   \n",
       "max        87.375200     179.999400     683.578000       8.800000   \n",
       "\n",
       "             tsunami           felt           cdi           mmi  \\\n",
       "count  124787.000000   18785.000000  18785.000000  11361.000000   \n",
       "mean        0.005594      99.256588      3.203513      3.226575   \n",
       "std         0.074581    1668.624437      1.491801      1.599891   \n",
       "min         0.000000       0.000000      0.000000      0.000000   \n",
       "25%         0.000000       1.000000      2.000000      2.295000   \n",
       "50%         0.000000       3.000000      3.100000      3.341000   \n",
       "75%         0.000000      10.000000      4.100000      4.095000   \n",
       "max         1.000000  184675.000000      9.100000      9.953000   \n",
       "\n",
       "                 sig           nst           dmin            rms  \\\n",
       "count  124787.000000  97025.000000  120808.000000  124768.000000   \n",
       "mean      287.396139     45.385663       3.204956       0.661795   \n",
       "std        91.838854     39.526695       4.477518       0.259581   \n",
       "min       138.000000      0.000000       0.000000       0.000000   \n",
       "25%       246.000000     20.000000       0.837000       0.490000   \n",
       "50%       284.000000     32.000000       1.823000       0.660000   \n",
       "75%       326.000000     56.000000       3.754000       0.830000   \n",
       "max      2910.000000    619.000000      62.558000       3.900000   \n",
       "\n",
       "                 gap  \n",
       "count  121762.000000  \n",
       "mean      123.193362  \n",
       "std        62.820818  \n",
       "min         8.000000  \n",
       "25%        76.000000  \n",
       "50%       114.000000  \n",
       "75%       157.000000  \n",
       "max       359.000000  "
      ]
     },
     "execution_count": 75,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.describe()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 76,
   "id": "0c953434",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "missing values in each column:\n",
      "id                0\n",
      "time              0\n",
      "updated           0\n",
      "latitude          0\n",
      "longitude         0\n",
      "depth_km          0\n",
      "mag               0\n",
      "magType           0\n",
      "place             1\n",
      "status            0\n",
      "tsunami           0\n",
      "alert        119702\n",
      "felt         106002\n",
      "cdi          106002\n",
      "mmi          113426\n",
      "sig               0\n",
      "net               0\n",
      "code              0\n",
      "ids               0\n",
      "sources           0\n",
      "types             0\n",
      "nst           27762\n",
      "dmin           3979\n",
      "rms              19\n",
      "gap            3025\n",
      "type              0\n",
      "dtype: int64\n"
     ]
    }
   ],
   "source": [
    "missing_values = df.isnull().sum()\n",
    "print(\"missing values in each column:\")\n",
    "print(missing_values)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 77,
   "id": "40a89ad4",
   "metadata": {},
   "outputs": [],
   "source": [
    "df.drop(columns=['alert','felt','cdi','mmi'],inplace=True)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 78,
   "id": "e51933a4",
   "metadata": {},
   "outputs": [],
   "source": [
    "df.dropna(subset=['place'],inplace=True)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 79,
   "id": "e5ce225b",
   "metadata": {},
   "outputs": [],
   "source": [
    "for col in['nst','dmin','rms','gap']:\n",
    "    df[col]=df[col].fillna(df[col].median())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 80,
   "id": "a9a2dad7",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "id           0\n",
      "time         0\n",
      "updated      0\n",
      "latitude     0\n",
      "longitude    0\n",
      "depth_km     0\n",
      "mag          0\n",
      "magType      0\n",
      "place        0\n",
      "status       0\n",
      "tsunami      0\n",
      "sig          0\n",
      "net          0\n",
      "code         0\n",
      "ids          0\n",
      "sources      0\n",
      "types        0\n",
      "nst          0\n",
      "dmin         0\n",
      "rms          0\n",
      "gap          0\n",
      "type         0\n",
      "dtype: int64\n"
     ]
    }
   ],
   "source": [
    "print(df.isnull().sum())\n",
    "df.to_csv(\"cleaned_earthquake_data.csv\",index=False)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 81,
   "id": "c2b5a03c",
   "metadata": {},
   "outputs": [],
   "source": [
    "df['time'] = pd.to_datetime(df['time'])\n",
    "df['year'] = df['time'].dt.year\n",
    "df['month'] = df['time'].dt.month\n",
    "\n",
    "def categorize_depth(depth):\n",
    "    if depth < 70:\n",
    "        return 'Shallow'\n",
    "    elif depth <= 300:\n",
    "        return 'Intermediate'\n",
    "    else:\n",
    "        return 'Deep'"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 82,
   "id": "12ca49cb",
   "metadata": {},
   "outputs": [],
   "source": [
    "df['depth_category'] = df['depth_km'].apply(categorize_depth)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 83,
   "id": "fb48d386",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>id</th>\n",
       "      <th>time</th>\n",
       "      <th>updated</th>\n",
       "      <th>latitude</th>\n",
       "      <th>longitude</th>\n",
       "      <th>depth_km</th>\n",
       "      <th>mag</th>\n",
       "      <th>magType</th>\n",
       "      <th>place</th>\n",
       "      <th>status</th>\n",
       "      <th>...</th>\n",
       "      <th>sources</th>\n",
       "      <th>types</th>\n",
       "      <th>nst</th>\n",
       "      <th>dmin</th>\n",
       "      <th>rms</th>\n",
       "      <th>gap</th>\n",
       "      <th>type</th>\n",
       "      <th>year</th>\n",
       "      <th>month</th>\n",
       "      <th>depth_category</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>us6000ddi8</td>\n",
       "      <td>2021-01-31 23:20:49.923</td>\n",
       "      <td>2021-04-16 19:02:44.040</td>\n",
       "      <td>-31.7493</td>\n",
       "      <td>-68.9337</td>\n",
       "      <td>17.27</td>\n",
       "      <td>4.7</td>\n",
       "      <td>mwr</td>\n",
       "      <td>29 km SW of Villa Basilio Nievas, Argentina</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,dyfi,moment-tensor,origin,phase-data,</td>\n",
       "      <td>32.0</td>\n",
       "      <td>0.294</td>\n",
       "      <td>0.82</td>\n",
       "      <td>42.0</td>\n",
       "      <td>earthquake</td>\n",
       "      <td>2021</td>\n",
       "      <td>1</td>\n",
       "      <td>Shallow</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>us6000dev6</td>\n",
       "      <td>2021-01-31 23:08:17.161</td>\n",
       "      <td>2021-04-16 19:03:47.040</td>\n",
       "      <td>-15.4902</td>\n",
       "      <td>-177.2052</td>\n",
       "      <td>426.71</td>\n",
       "      <td>4.1</td>\n",
       "      <td>mb</td>\n",
       "      <td>Fiji region</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,origin,phase-data,</td>\n",
       "      <td>32.0</td>\n",
       "      <td>1.471</td>\n",
       "      <td>0.29</td>\n",
       "      <td>64.0</td>\n",
       "      <td>earthquake</td>\n",
       "      <td>2021</td>\n",
       "      <td>1</td>\n",
       "      <td>Deep</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>us6000dev5</td>\n",
       "      <td>2021-01-31 22:54:19.760</td>\n",
       "      <td>2021-04-16 19:03:47.040</td>\n",
       "      <td>19.7529</td>\n",
       "      <td>121.3159</td>\n",
       "      <td>46.73</td>\n",
       "      <td>4.7</td>\n",
       "      <td>mb</td>\n",
       "      <td>103 km SW of Basco, Philippines</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,origin,phase-data,</td>\n",
       "      <td>32.0</td>\n",
       "      <td>3.057</td>\n",
       "      <td>0.69</td>\n",
       "      <td>106.0</td>\n",
       "      <td>earthquake</td>\n",
       "      <td>2021</td>\n",
       "      <td>1</td>\n",
       "      <td>Shallow</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>us6000ddhs</td>\n",
       "      <td>2021-01-31 22:06:00.832</td>\n",
       "      <td>2021-04-16 19:02:43.040</td>\n",
       "      <td>28.1524</td>\n",
       "      <td>57.2570</td>\n",
       "      <td>10.00</td>\n",
       "      <td>4.9</td>\n",
       "      <td>mb</td>\n",
       "      <td>114 km N of M?n?b, Iran</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,origin,phase-data,</td>\n",
       "      <td>32.0</td>\n",
       "      <td>3.330</td>\n",
       "      <td>0.61</td>\n",
       "      <td>71.0</td>\n",
       "      <td>earthquake</td>\n",
       "      <td>2021</td>\n",
       "      <td>1</td>\n",
       "      <td>Shallow</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>us6000dev4</td>\n",
       "      <td>2021-01-31 21:51:14.016</td>\n",
       "      <td>2021-04-16 19:03:46.040</td>\n",
       "      <td>71.3212</td>\n",
       "      <td>-3.7578</td>\n",
       "      <td>10.00</td>\n",
       "      <td>4.0</td>\n",
       "      <td>mb</td>\n",
       "      <td>184 km ENE of Olonkinbyen, Svalbard and Jan Mayen</td>\n",
       "      <td>reviewed</td>\n",
       "      <td>...</td>\n",
       "      <td>,us,</td>\n",
       "      <td>,origin,phase-data,</td>\n",
       "      <td>32.0</td>\n",
       "      <td>6.023</td>\n",
       "      <td>0.50</td>\n",
       "      <td>65.0</td>\n",
       "      <td>earthquake</td>\n",
       "      <td>2021</td>\n",
       "      <td>1</td>\n",
       "      <td>Shallow</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "<p>5 rows × 25 columns</p>\n",
       "</div>"
      ],
      "text/plain": [
       "           id                    time                  updated  latitude  \\\n",
       "0  us6000ddi8 2021-01-31 23:20:49.923  2021-04-16 19:02:44.040  -31.7493   \n",
       "1  us6000dev6 2021-01-31 23:08:17.161  2021-04-16 19:03:47.040  -15.4902   \n",
       "2  us6000dev5 2021-01-31 22:54:19.760  2021-04-16 19:03:47.040   19.7529   \n",
       "3  us6000ddhs 2021-01-31 22:06:00.832  2021-04-16 19:02:43.040   28.1524   \n",
       "4  us6000dev4 2021-01-31 21:51:14.016  2021-04-16 19:03:46.040   71.3212   \n",
       "\n",
       "   longitude  depth_km  mag magType  \\\n",
       "0   -68.9337     17.27  4.7     mwr   \n",
       "1  -177.2052    426.71  4.1      mb   \n",
       "2   121.3159     46.73  4.7      mb   \n",
       "3    57.2570     10.00  4.9      mb   \n",
       "4    -3.7578     10.00  4.0      mb   \n",
       "\n",
       "                                               place    status  ...  sources  \\\n",
       "0        29 km SW of Villa Basilio Nievas, Argentina  reviewed  ...     ,us,   \n",
       "1                                        Fiji region  reviewed  ...     ,us,   \n",
       "2                    103 km SW of Basco, Philippines  reviewed  ...     ,us,   \n",
       "3                            114 km N of M?n?b, Iran  reviewed  ...     ,us,   \n",
       "4  184 km ENE of Olonkinbyen, Svalbard and Jan Mayen  reviewed  ...     ,us,   \n",
       "\n",
       "                                    types   nst   dmin   rms    gap  \\\n",
       "0  ,dyfi,moment-tensor,origin,phase-data,  32.0  0.294  0.82   42.0   \n",
       "1                     ,origin,phase-data,  32.0  1.471  0.29   64.0   \n",
       "2                     ,origin,phase-data,  32.0  3.057  0.69  106.0   \n",
       "3                     ,origin,phase-data,  32.0  3.330  0.61   71.0   \n",
       "4                     ,origin,phase-data,  32.0  6.023  0.50   65.0   \n",
       "\n",
       "         type  year  month  depth_category  \n",
       "0  earthquake  2021      1         Shallow  \n",
       "1  earthquake  2021      1            Deep  \n",
       "2  earthquake  2021      1         Shallow  \n",
       "3  earthquake  2021      1         Shallow  \n",
       "4  earthquake  2021      1         Shallow  \n",
       "\n",
       "[5 rows x 25 columns]"
      ]
     },
     "execution_count": 83,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 84,
   "id": "7559f27b",
   "metadata": {},
   "outputs": [],
   "source": [
    "df.to_csv(\"cleaned_earthquake_data.csv\",index=False)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 85,
   "id": "c0e48fce",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: pymysql in c:\\Users\\JANAASHA\\AppData\\Local\\Programs\\Python\\Python314\\Lib\\site-packages (1.2.3)\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "\n",
      "[notice] A new release of pip is available: 26.2.1 -> 26.3\n",
      "[notice] To update, run: python.exe -m pip install --upgrade pip\n"
     ]
    }
   ],
   "source": [
    "!pip install pymysql"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 86,
   "id": "3437c7b1",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pymysql\n",
    "\n",
    "connection =pymysql.connect(\n",
    "    host='localhost',\n",
    "    user='root',\n",
    "    password='Aishwaryaraghul0514',\n",
    "    port = 3306,\n",
    "    \n",
    ")\n",
    "\n",
    "cursor = connection.cursor()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 87,
   "id": "263d293a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "1"
      ]
     },
     "execution_count": 87,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "cursor.execute(\"CREATE DATABASE IF NOT EXISTS EARTH_DATABASE\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 88,
   "id": "5581fb3b",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "0"
      ]
     },
     "execution_count": 88,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "cursor.execute(\"USE EARTH_DATABASE\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 91,
   "id": "a45d6ca2",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "0"
      ]
     },
     "execution_count": 91,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "create_query = \"\"\"\n",
    "CREATE TABLE IF NOT EXISTS earth_data(\n",
    "id VARCHAR(50) PRIMARY KEY,\n",
    "time DATETIME(3),\n",
    "updated DATETIME(3),\n",
    "latitude DECIMAL(9, 6),\n",
    "longitude DECIMAL(9, 6),\n",
    "depth_km DECIMAL(8, 2),\n",
    "mag DECIMAL(4, 2),\n",
    "magType VARCHAR(20),\n",
    "place TEXT,\n",
    "status VARCHAR(50),\n",
    "tsunami INT,\n",
    "sig INT,\n",
    "net VARCHAR(20),\n",
    "code VARCHAR(50),\n",
    "ids TEXT,\n",
    "sources TEXT,\n",
    "types TEXT,\n",
    "nst INT,\n",
    "dmin DECIMAL(8, 4),\n",
    "rms DECIMAL(6, 3),\n",
    "gap DECIMAL(6, 2),\n",
    "type VARCHAR(50),\n",
    "year INT,\n",
    "month INT,\n",
    "depth_category VARCHAR(50)\n",
    ");\n",
    "\"\"\"\n",
    "\n",
    "cursor.execute(create_query)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 92,
   "id": "a50b4ca7",
   "metadata": {},
   "outputs": [],
   "source": [
    "insert_query = \"\"\"\n",
    "INSERT IGNORE INTO earth_data (\n",
    "    id, time, updated, latitude, longitude, depth_km, mag, magType, place, status, tsunami, sig, net, code, ids, sources, types, nst, dmin, rms, gap, type, year, month, depth_category\n",
    ") VALUES (\n",
    "    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s\n",
    ")\n",
    "\"\"\"\n",
    "\n",
    "for dic in all_records:\n",
    "    values = (\n",
    "        dic[\"id\"],\n",
    "        pd.to_datetime(dic[\"time\"]) if pd.notna(dic[\"time\"]) else None,\n",
    "        pd.to_datetime(dic[\"updated\"]) if pd.notna(dic[\"updated\"]) else None,\n",
    "        dic[\"latitude\"],\n",
    "        dic[\"longitude\"],\n",
    "        dic[\"depth_km\"],\n",
    "        dic[\"mag\"],\n",
    "        dic[\"magType\"],\n",
    "        dic[\"place\"],\n",
    "        dic[\"status\"],\n",
    "        dic[\"tsunami\"],\n",
    "        dic[\"sig\"],\n",
    "        dic[\"net\"],\n",
    "        dic[\"code\"],\n",
    "        dic[\"ids\"],\n",
    "        dic[\"sources\"],\n",
    "        dic[\"types\"],\n",
    "        dic[\"nst\"],\n",
    "        dic[\"dmin\"],\n",
    "        dic[\"rms\"],\n",
    "        dic[\"gap\"],\n",
    "        dic[\"type\"],\n",
    "        dic[\"year\"],\n",
    "        dic[\"month\"],\n",
    "        dic[\"depth_category\"],\n",
    "    )\n",
    "    cursor.execute(insert_query, values)\n",
    "\n",
    "connection.commit()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "ee870ca8",
   "metadata": {},
   "source": [
    "# Magnitude & Depth"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "609d4de7",
   "metadata": {},
   "source": [
    "### 1.Top 10 strongest earthquakes"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 110,
   "id": "d8aa295e",
   "metadata": {},
   "outputs": [],
   "source": [
    "query1 = \"\"\"\n",
    "SELECT *\n",
    "FROM earth_data\n",
    "WHERE mag IS NOT NULL\n",
    "ORDER BY mag DESC\n",
    "LIMIT 10;\n",
    "\"\"\"\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "85e54cac",
   "metadata": {},
   "source": [
    "### 2.Top 10 deepest earthquakes."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 109,
   "id": "469225de",
   "metadata": {},
   "outputs": [],
   "source": [
    "query2 = \"\"\"\n",
    "SELECT *\n",
    "FROM earth_data\n",
    "WHERE depth_km IS NOT NULL\n",
    "ORDER BY depth_km DESC\n",
    "LIMIT 10;\n",
    "\"\"\"\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "ad1ba23f",
   "metadata": {},
   "source": [
    "### 3.Shallow earthquakes < 50 km and mag > 7.5."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 108,
   "id": "573c2587",
   "metadata": {},
   "outputs": [],
   "source": [
    "query3=\"\"\"\n",
    "SELECT *\n",
    "FROM earth_data\n",
    "WHERE depth_km<50 AND mag> 7.5\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c454ab15",
   "metadata": {},
   "source": [
    "### 4.Average depth per continent."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "053c2b15",
   "metadata": {},
   "outputs": [],
   "source": [
    "query4=\"\"\"\n",
    "SELECT continent,\n",
    "AVG(depth_km) FROM earth_data\n",
    "GROUP BY continent\n",
    "\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "7c13d1fd",
   "metadata": {},
   "source": [
    "### 5.Average magnitude per magnitude type."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "0706217f",
   "metadata": {},
   "outputs": [],
   "source": [
    "query5 = \"\"\"\n",
    "SELECT\n",
    "    YEAR(time) AS earthquake_year,\n",
    "    COUNT(*) AS earthquake_count\n",
    "FROM earth_data\n",
    "WHERE time IS NOT NULL\n",
    "GROUP BY YEAR(time)\n",
    "ORDER BY earthquake_count DESC\n",
    "LIMIT 1;\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "5011348b",
   "metadata": {},
   "source": [
    "# Time Analysis"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "0a007508",
   "metadata": {},
   "source": [
    "### 6. Year with most earthquakes."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "ba012b8e",
   "metadata": {},
   "outputs": [],
   "source": [
    "query6 = \"\"\"\n",
    "SELECT\n",
    "    MONTH(time) AS month_number,\n",
    "    MONTHNAME(time) AS month_name,\n",
    "    COUNT(*) AS earthquake_count\n",
    "FROM earth_data\n",
    "WHERE time IS NOT NULL\n",
    "GROUP BY MONTH(time), MONTHNAME(time)\n",
    "ORDER BY earthquake_count DESC\n",
    "LIMIT 1;\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "d305183b",
   "metadata": {},
   "source": [
    "### 7. Month with highest number of earthquakes."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "37645e7c",
   "metadata": {},
   "outputs": [],
   "source": [
    "query7 = \"\"\"\n",
    "SELECT\n",
    "    DAYOFWEEK(time) AS day_number,\n",
    "    DAYNAME(time) AS day_name,\n",
    "    COUNT(*) AS earthquake_count\n",
    "FROM earth_data\n",
    "WHERE time IS NOT NULL\n",
    "GROUP BY DAYOFWEEK(time), DAYNAME(time)\n",
    "ORDER BY earthquake_count DESC\n",
    "LIMIT 1;\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "2c4d3ed8",
   "metadata": {},
   "source": [
    "### 8. Day of week with most earthquakes."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "baee9291",
   "metadata": {},
   "outputs": [],
   "source": [
    "query8 = \"\"\"\n",
    "SELECT\n",
    "    HOUR(time) AS hour_of_day,\n",
    "    COUNT(*) AS earthquake_count\n",
    "FROM earth_data\n",
    "WHERE time IS NOT NULL\n",
    "GROUP BY HOUR(time)\n",
    "ORDER BY hour_of_day;\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c535ad14",
   "metadata": {},
   "source": [
    "### 9. Count of earthquakes per hour of day."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "44ca001f",
   "metadata": {},
   "outputs": [],
   "source": [
    "query9 = \"\"\"\n",
    "SELECT\n",
    "    net,\n",
    "    COUNT(*) AS earthquake_count\n",
    "FROM earth_data\n",
    "WHERE net IS NOT NULL\n",
    "GROUP BY net\n",
    "ORDER BY earthquake_count DESC\n",
    "LIMIT 1;\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c470a9ce",
   "metadata": {},
   "source": [
    "### 10.   Most active reporting network (net)."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "f02b0510",
   "metadata": {},
   "outputs": [],
   "source": [
    "query10 = \"\"\"\n",
    "SELECT\n",
    "    net,\n",
    "    COUNT(*) AS earthquake_count\n",
    "FROM earth_data\n",
    "WHERE net IS NOT NULL\n",
    "GROUP BY net\n",
    "ORDER BY earthquake_count DESC;\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "04f7013c",
   "metadata": {},
   "source": [
    "# Casualties & Economic Loss"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "88ffd14a",
   "metadata": {},
   "source": [
    "### 11.  Top 5 places with highest casualties."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "b0f7c053",
   "metadata": {},
   "outputs": [],
   "source": [
    "query11 = \"\"\"\n",
    "SELECT place, casualties\n",
    "FROM earth_data\n",
    "WHERE casualties > 0\n",
    "ORDER BY casualties DESC\n",
    "LIMIT 5;\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "fe79fdc2",
   "metadata": {},
   "source": [
    "### 12.  Total estimated economic loss per continent."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "374257c4",
   "metadata": {},
   "source": [
    "### 13.  Average economic loss by alert level."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "adde6688",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "markdown",
   "id": "a0f07789",
   "metadata": {},
   "source": [
    "# Event Type & Quality Metrics"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "1d21faa9",
   "metadata": {},
   "source": [
    "### 14.  Count of reviewed vs automatic earthquakes (status)."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "2be617f1",
   "metadata": {},
   "outputs": [],
   "source": [
    "query14 = \"\"\"\n",
    "SELECT\n",
    "    status,\n",
    "    COUNT(*) AS earthquake_count\n",
    "FROM earth_data\n",
    "WHERE status IS NOT NULL\n",
    "GROUP BY status\n",
    "ORDER BY earthquake_count DESC;\n",
    "\"\"\""
   ]
  },
  {
   "cell_type": "markdown",
   "id": "cf220121",
   "metadata": {},
   "source": [
    "### 15.  Count by earthquake type (type)."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "7bb16793",
   "metadata": {},
   "source": [
    "### 16.  Number of earthquakes by data type (types)."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "e7386875",
   "metadata": {},
   "source": [
    "### 17.  Average RMS and gap per continent."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "f67ffc8d",
   "metadata": {},
   "source": [
    "### 18.  Events with high station coverage (nst > threshold)."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "8076a108",
   "metadata": {},
   "source": [
    "### 19.  Number of tsunamis triggered per year."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "2f77741c",
   "metadata": {},
   "source": [
    "### 20.  Count earthquakes by alert levels (red, orange, etc.)."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9df1d665",
   "metadata": {},
   "source": [
    "# Tsunamis & Alerts\n",
    "Seismic Pattern & Trends Analysis.\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "afe3c8a3",
   "metadata": {},
   "source": [
    "### 21.Find the top 5 countries with the highest average magnitude of earthquakes in the             past 5 years  "
   ]
  },
  {
   "cell_type": "markdown",
   "id": "7cf32bdd",
   "metadata": {},
   "source": [
    "### 22.Find countries that have experienced both shallow and deep earthquakes within the same month."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "64c5873e",
   "metadata": {},
   "source": [
    "### 23.Compute the year-over-year growth rate in the total number of earthquakes globally."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "cfe9c319",
   "metadata": {},
   "source": [
    "### 24. List the 3 most seismically active regions by combining both frequency and average magnitude.\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "5a25ea49",
   "metadata": {},
   "source": [
    "# Depth, Location & Distance-Based  Analysis."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "7b7ea772",
   "metadata": {},
   "source": [
    "###       25. For each country, calculate the average depth of earthquakes within ±5° latitude range of the equator."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "1842ebc1",
   "metadata": {},
   "source": [
    "###    26. Identify countries having the highest ratio of shallow to deep earthquakes."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "65f24d6a",
   "metadata": {},
   "source": [
    "###        27. Find the average magnitude difference between earthquakes with tsunami alerts and those without."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9c9eb475",
   "metadata": {},
   "source": [
    "###     28. Using the gap and rms columns, identify events with the lowest data reliability (highest average error margins)."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "d37eac2d",
   "metadata": {},
   "source": [
    "### 29. Find pairs of consecutive earthquakes (by time) that occurred within 50 km of each other and within 1 hour."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "0a65535c",
   "metadata": {},
   "source": [
    "### 30. Determine the regions with the highest frequency of deep-focus earthquakes (depth > 300 km)."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
