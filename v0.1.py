import requests
import os
from dotenv import load_dotenv

load_dotenv()

class GitHub:
    def __init__(self,url):
        self.url = url
        self.token = os.getenv("GITHUB_TOKEN")
        self.headers = {"Accept": "application/vnd.github+json"}
        if self.token:
            self.headers["Authorization"] = f"Bearer {self.token}"
        else:
            print("GitHub token missing. Using unauthenticated access.")

    def repo_info(self,url_info = None):
        try:
            if url_info is None:
                url_info = self.url

            response_data = requests.get(url_info, headers = self.headers, timeout = 10)
            print("Remaining:", response_data.headers.get("X-RateLimit-Remaining"))
            response_data.raise_for_status()
            response = response_data.json()

        except requests.exceptions.HTTPError as e:
            print(f"HTTP error occurred: {e.response.status_code}")
            return None
        except requests.exceptions.Timeout:
            print("Timeout error occurred: Unable to Establish Connection in set time \nPlease try again ")
            return None
        except requests.exceptions.ConnectionError:
            print("Connection error occurred: Please check you internet connection")
            return None
        except requests.exceptions.JSONDecodeError:
            print("Invalid JSON response received")
            return None
        except requests.exceptions.RequestException:
            print("General request error")
            return None
        else:
            return response

    def display(self):
        response = self.repo_info()
        if response is None:
            print("Unable to retrieve Data.")
        else:
            print("\nName of the repositary: ",response["name"])
            print("Name of the repositary with owner: ",response["full_name"])  
            print("Repositary description: ",response["description"])  
            url_lang = response["languages_url"]
            print("\nProgramming Language used:")
            lang = self.repo_info(url_lang)
            if lang is None:
                print("Unable to retrieve programming languages.")
            elif not lang:
                print("No Programming Language Found")
            else:
                total = sum(lang.values())
                if total == 0:
                    for languages, byte_count in lang.items():
                        print(languages,": 0%")
                else:
                    for languages, byte_count in lang.items():
                        print(languages,": ",round((byte_count/total)*100,2),"%")
            print("\nNumber of Forks: ", response["forks_count"])
            print("Number of stars: ", response["stargazers_count"])
            print("Name of Default Branch: ", response["default_branch"])
            print("Repositary created on: ",response["created_at"])
            print("Repositary Last updated on: ",response["updated_at"])

class Main:
    @staticmethod
    def main():
        owner  = input("Enter the name the github owner: ")
        repo = input("Enter the name of the repo: ")
        url_repo = f"https://api.github.com/repos/{owner}/{repo}"
        github = GitHub(url_repo)
        github.display()

Main.main()