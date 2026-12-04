import requests
import time
import json
import os
import csv
import datetime

class WebMonitor:
    def check_status(self, url):
        try:
            stime =  time.perf_counter()
            response = requests.get(url,timeout=10)
            end = time.perf_counter()

            print("Response status code :",response.status_code)
            print("Time Taken : ",round(end-stime,3))

            result = "Successful" if response.ok else "Unsuccessful"
            self.save_history(url,response.status_code,round(end-stime,3),result)

        except requests.exceptions.ConnectionError:
            self.save_history(url,"N/A","N/A","Unsuccessful")
            print("Connection error")

        except requests.exceptions.InvalidURL:
            self.save_history(url,"N/A","N/A","Unsuccessful")
            print("Invalid URL")

        except requests.exceptions.Timeout:
            self.save_history(url,"N/A","N/A","Unsuccessful")
            print("Request Timeout")

        except requests.exceptions.RequestException as e:
            self.save_history(url,"N/A","N/A","Unsuccessful")
            print("Error :",e)


    def add_website(self):
        while True:
            weburl = input("Enter website's URL : ")
            if not weburl:
                print("URL can not be empty")
                print("Try Again")
                continue
            break

        try:
            if os.path.exists("website.json"):
                with open ("website.json","r") as file :
                    websites = json.load(file)
            else :
                websites = []
    
            if weburl not in websites:
                websites.append(weburl)
                with open ("website.json","w") as file:
                    json.dump(websites,file,indent=4)
                    print("Website added successfully")
    
            else:
                print("Website already exists")

        except OSError:
            print("Unable to Access file")

        except json.JSONDecodeError :
            print("Invalid JSON file")


    def view_website(self):
        try:
            if os.path.exists("website.json"):
                with open ("website.json","r") as file :
                    websites = json.load(file)

                    if not websites :
                        print("No Website Found")
                        return
                    
                for index, web in enumerate(websites, start=1):
                    print(index, web)
    
            else :
                print("There is no website")  

        except OSError:
            print("Unable to Read file")

        except json.JSONDecodeError :
            print("Invalid JSON file")


    def delete_website (self):
        while True:
            weburl = input("Enter website's URL : ")
            if not weburl:
                print("URL can not be empty")
                print("Try Again")
                continue
            break
        try:
            if os.path.exists("website.json"):
                with open ("website.json","r") as file :
                    websites = json.load(file)

            else :
                print("No website found")
                return
             
            if weburl in websites:
                websites.remove(weburl)

                with open ("website.json","w") as file:
                    json.dump(websites,file,indent=4)
                    print("Website deleted successfully")

            else:
                print("Website not exists")

        except OSError:
            print("Unable to Access file")

        except json.JSONDecodeError :
            print("Invalid JSON file")


    def check_all_websites (self):
        try:
            if os.path.exists("website.json"):
                with open ("website.json","r") as file :
                    websites = json.load(file)

                    if not websites :
                        print("No Website Found")
                        return
                    
                for index, web in enumerate(websites, start=1):
                    print(index, web)
                    self.check_status(web)
                
            else :
                print("There is no website")

        except OSError:
            print("Unable to Read Websites")

        except json.JSONDecodeError :
            print("Invalid JSON file")


    def save_history(self,url,status_code,time_taken,result):
        try:
            file_exists = os.path.exists("history.csv")

            with open ("history.csv","a",newline="") as file :
                writer =csv.writer(file)

                if not file_exists :
                    writer.writerow(["Website","Date&Time","Status code","Time Taken","Result"])
    
                writer.writerow([url,datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S"),status_code,time_taken,result])
                print("Website History saved successfully")

        except OSError:
            print("Unable to Save Website History")


    def view_history(self):
        try:
            if not os.path.exists("history.csv"):
                print("No Website History yet")

            else:
                with open ("history.csv","r",newline="") as file :
                    reader = csv.reader(file)

                    for rows in reader :
                        print(rows)

        except OSError:
            print("Unable to Read Website History")


    def check_api(self,api_url):
        try:
            stime =  time.perf_counter()
            response = requests.get(api_url,timeout=10)
            end = time.perf_counter()

            print("Response status code :",response.status_code)
            print("Time Taken : ",round(end-stime,3))

            result = "Successful" if response.ok else "Unsuccessful"

            try:
                response.json()
                print("Valid JSON")
                self.save_api_history(api_url,response.status_code,round(end-stime,3),result,"Valid")

            except ValueError :
                self.save_api_history(api_url,response.status_code,round(end-stime,3),result,"Not Valid")
                print("Not Valid json in API")

        except requests.exceptions.ConnectionError:
            self.save_api_history(api_url,"N/A","N/A","Unsuccessful","Not Valid")
            print("Connection error")

        except requests.exceptions.InvalidURL:
            self.save_api_history(api_url,"N/A","N/A","Unsuccessful","Not Valid")
            print("Invalid URL")

        except requests.exceptions.Timeout:
            self.save_api_history(api_url,"N/A","N/A","Unsuccessful","Not Valid")
            print("Request Timeout")

        except requests.exceptions.RequestException as e:
            self.save_api_history(api_url,"N/A","N/A","Unsuccessful","Not Valid")
            print("Error :",e)


    def add_api(self):
        while True:
            apiurl = input("Enter API's URL : ")

            if not apiurl:
                print("URL can not be empty")
                print("Try Again")
                continue
            break

        try:
            if os.path.exists("api.json"):
                with open ("api.json","r") as file :
                    apis = json.load(file)

            else :
                apis = []
    
            if apiurl not in apis:
                apis.append(apiurl)

                with open ("api.json","w") as file:
                    json.dump(apis,file,indent=4)
                    print("API added successfully")
    
            else:
                print("API already exists")

        except OSError:
            print("Unable to Access file")

        except json.JSONDecodeError :
            print("Invalid JSON file")


    def view_api(self):
        try:
            if os.path.exists("api.json"):
                with open ("api.json","r") as file :
                    apis = json.load(file)

                    if not apis :
                        print("No API Found")
                        return
                    
                for index, api in enumerate(apis, start=1):
                    print(index, api)
    
            else :
                print("There is no API")  

        except OSError:
            print("Unable to Read file")

        except json.JSONDecodeError :
            print("Invalid JSON file")


    def delete_api(self):
        while True:
            apiurl = input("Enter API's URL : ")

            if not apiurl:
                print("URL can not be empty")
                print("Try Again")
                continue
            break
        try:
            if os.path.exists("api.json"):
                with open ("api.json","r") as file :
                    apis = json.load(file)

            else :
                print("No API found")
                return
             
            if apiurl in apis:
                apis.remove(apiurl)

                with open ("api.json","w") as file:
                    json.dump(apis,file,indent=4)
                    print("API deleted successfully")

            else:
                print("API not exists")

        except OSError:
            print("Unable to Access file")

        except json.JSONDecodeError :
            print("Invalid JSON file")


    def check_all_api(self):
        try:
            if os.path.exists("api.json"):
                with open ("api.json","r") as file :
                    apis = json.load(file)

                    if not apis :
                        print("No API Found")
                        return
                    
                for index,api in enumerate(apis, start=1):
                    print(index, api)
                    self.check_api(api)
                
            else :
                print("There is no API")

        except OSError:
            print("Unable to Read API")

        except json.JSONDecodeError :
            print("Invalid JSON file")

    def save_api_history(self,api_url,status_code,time_taken,result,json_validity):
        try:
            api_exists = os.path.exists("api_history.csv")
            with open ("api_history.csv","a",newline="") as file :
                writer =csv.writer(file)

                if not api_exists :
                    writer.writerow(["API","Date&Time","Status code","Time Taken","Result","JSON Validity"])
    
                writer.writerow([api_url,datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S"),status_code,time_taken,result,json_validity])
                print("API History saved successfully")

        except OSError:
            print("Unable to Save History")


    def view_api_history(self):
        try:
            if not os.path.exists("api_history.csv"):
                print("No API History yet")

            else:
                with open ("api_history.csv","r",newline="") as file :
                    reader = csv.reader(file)

                    for rows in reader :
                        print(rows)

        except OSError:
            print("Unable to Read API History")

    def run_menu(self): 
        while True:
            print("======================================================")
            print("     PyWATCH - WEBSITES & API's MONITORING SYSTEM")
            print("======================================================")
            print("Enter 1  : Check Website Status")
            print("Enter 2  : Add Website")
            print("Enter 3  : View Website")
            print("Enter 4  : Delete Website")
            print("Enter 5  : Check All Websites")
            print("Enter 6  : View History")
            print("Enter 7  : Check Api Status")
            print("Enter 8  : Add API")
            print("Enter 9  : View API")
            print("Enter 10 : Delete API")
            print("Enter 11 : Check All API")
            print("Enter 12 : View API History")
            print("Enter 13 : Exit")
            print("======================================================")

            try :
                choice = int(input("Enter your choice : "))
                if choice == 1:
                    print("Check Website Status")
                    wurl = input("Enter Website's URL : ")

                    if not wurl:
                        print("URL can not be empty")
                        print("Try Again")
                        continue

                    else:
                        self.check_status(wurl)

                elif choice == 2:
                    print("Add Website")
                    self.add_website()

                elif choice == 3:
                    print("View Website")
                    self.view_website()

                elif choice == 4:
                    print("Delete Website")
                    self.delete_website()

                elif choice == 5:
                    print("Check All Websites")
                    self.check_all_websites()

                elif choice == 6:
                    print("View History")
                    self.view_history()

                elif choice == 7:
                    print("Check API Status")
                    api_url = input("Enter API's URL : ")

                    if not api_url:
                        print("URL can not be empty")
                        print("Try Again")
                        continue

                    else:
                        self.check_api(api_url)

                elif choice == 8:
                    print("Add API")
                    self.add_api()
                    
                elif choice == 9:
                    print("View API")
                    self.view_api()

                elif choice == 10:
                    print("Delete API")
                    self.delete_api()

                elif choice == 11:
                    print("Check All API")
                    self.check_all_api()

                elif choice == 12:
                    print("View API History")
                    self.view_api_history()

                elif choice == 13:
                    print("Thanks For Using PyWATCH")
                    break

                else :
                    print("Invalid number")
                    print("Try again")

            except ValueError :
                print("Invalid Input") 
                
site = WebMonitor()
site.run_menu()