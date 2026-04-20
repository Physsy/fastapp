FROM python:3.7-alpine
RUN pip install fastapi
RUN pip install uvicorn
RUN pip install jinja2
COPY . /app
EXPOSE 8000
WORKDIR /app
CMD [ "uvicorn" ,"app:app","--reload" ]