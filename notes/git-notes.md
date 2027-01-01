# GIT BASICS

`git status`: It shows the current state of a Git repository: which files are modified, staged or untracked.
- Untracked: a new file that Git is not saving yet.
- Modified: Git knows the file, and you changed it.
- Staged: you chose it with git add, and it is ready to commit.

`git add`: It chooses the files to be staged for the next commit.
git add . :adds all changes in the current folder.

`git commit`: It saves a snapshot of the staged files in the Git repository on my Mac.

`git push`: It sends my commits to GitHub, so they can be accessed online.

`git log`: It shows the list of commits.

Remote: It is an online copy of my repository.

origin: It is the name of the remote, so there is no need to type the long 
address each time.

`git clone`: It copies an online repository to my computer for the first time.

`git pull`: It brings new changes from GitHub to my local copy.

I practised 3 commits in a local practice folder.

  - ecace5f Add ball to cart
  - c3ec245 Add Puzzle to cart
  - 61c9a99 Add cart file

    
Branch: a separate line of work, so I can make changes without breaking `main`.

`git branch name`: makes a new branch.

`git checkout name`: moves me to that branch.

`git merge name`: brings that branch into the branch I am on now.

- Rebase: moves my commits on top of another branch, so the history is a straight line.