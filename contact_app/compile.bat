@echo off
set CLASSPATH=WEB-INF\lib\javax.servlet-api-3.0.1.jar

javac -d WEB-INF\classes WEB-INF\ContactServlet.java

echo Compilation Successful
pause
