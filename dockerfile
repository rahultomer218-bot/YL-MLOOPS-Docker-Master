# 1. आधार इमेज (Base Image) - पायथन का हल्का वर्जन इस्तेमाल करें
FROM python:3.8-slim

# 2. वर्किंग डायरेक्टरी सेट करें
WORKDIR /app

# 3. ज़रूरी फाइलें कंटेनर में कॉपी करें
COPY requirements.txt .

# 4. लाइब्रेरीज़ इंस्टॉल करें
RUN pip install --no-cache-dir -r requirements.txt

# 5. पूरा कोड कंटेनर में कॉपी करें
COPY . .

# 6. पोर्ट को खोलें (Flask के लिए 5000)
EXPOSE 5000

# 7. ऐप को चलाने की कमांड
CMD ["python", "app.py"]