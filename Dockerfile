FROM python as firststage
WORKDIR /mypyapp
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

FROM firststage as finalstage
RUN pip install -r requirements.txt --production 
COPY . .
CMD ["python","app.py"]

