# Cloning a Repository

This guide provides step-by-step instructions on how to clone a Git repository. Cloning a repository allows you to create a local copy of the project on your machine, enabling you to make changes and contribute to the project.

---

## Table of Contents

- [Step 1: Find the Repository URL](#step-1-find-the-repository-url)
- [Step 2: Open Your Terminal](#step-2-open-your-terminal)
- [Step 3: Clone the Repository](#step-3-clone-the-repository)
- [Step 4: Navigate to the Cloned Repository](#step-4-navigate-to-the-cloned-repository)
- [Verifying the Clone](#verifying-the-clone)
- [Common Issues](#common-issues)

---

## Step 1: Find the Repository URL

1. Go to the repository page you want to clone (e.g., on GitHub).
2. Click on the green **Code** button.
3. Copy the URL provided in the HTTPS tab. It should look something like this:

   https://github.com/Shiva-programmer-2008/Calculator.git

## Step 2: Open Your Terminal

1.Open a terminal (Command Prompt, Git Bash, or your preferred terminal application).
2.Navigate to the directory where you want to clone the repository. You can use the cd command for this. For example:

    cd path/to/your/directory
    
## Step 3: Clone the Repository

1.Run the following command, replacing repository-url with the URL you copied:
    '''bash
    git clone https://github.com/username/repository-name.git

## Step 4: Navigate to the Cloned Repository

1.After cloning, navigate into the newly created directory:
      
      
      cd repository-name

## Verifying the Clone

1.To verify that the repository was cloned successfully, you can check the contents of the directory:
        
        
        ls

## Common Issues
    **Permission Denied (publickey): This error occurs when you try to clone a repository using SSH without having your SSH key set up correctly. You can either set up SSH keys or clone using HTTPS.**
    **Repository Not Found: Ensure that the URL is correct and that the repository exists. If the repository is private, ensure you have the necessary permissions to access it.**
