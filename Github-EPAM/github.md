# Intro

- status of git => `git status`
- the prev commits => `git log`
- contents of the commit => `git show -s --pretty=raw <hash of commit>`
- contents of tree => `git ls-tree <hash of tree>`
- contents of blob => `git show <hash of blob>`
- git graph => `gitk&`
- git gui => `gitgui&`
 
# Undoing changes
![undoing changes at different levels](image.png)

### for working directory
- go back to the remote state => `git checkout <file (or) .>`
(after going back no coming first, new files are untracked so this doesn't work on it.)
- remove new files => `git clean -xdf`

### staging area (local branch)
- add something to the commit
- add contents a commit => `git commit -amend -m "commit message" `
- undo a commit => `git reset HEAD~1` or `git reset HEAD^`(for reset one commit, add ^ to increase no of commits or increase the number after ~)

### Git Reset (commit)
![alt text](image-1.00png)

- delete all the commits in local branch => `git reset --hard`(dangerous command)

### pushed to remote repository
- when you enter `git revert <hash of commit>`
- insert button to enter editor
- esc to exit the editor
- `:wq` to exit the editor or `:q!` for 
- then `git push`
- Another new commit is created after the revert

## .gitignore
![brief summary of .gitignore file](image-2.png)

# Branching and merge
![Branching](image-3.png)

- To view all branches => `git branch -all`
- A branch occupies 41 bytes.

## Fast-Forward merge
![alt text](image-4.png)
![alt text](image-5.png)

- create and switch branch => `git checkout -b <branch name>`
- switch branch => `git checkout <branch name>`
- to merge branch1, branch2. when ur in branch1 => `git merge branch2`

## Non Fast-Forward merge
![alt text](image-6.png)

## Conflicts solving
- abort the merge `git merge abort`(u can see by running `git status`)

## how to avoid conflicts
![alt text](image-7.png)
- give priority to ur code `git checkout --Xours`
- give priority to other code `git checkout --Xtheirs`

## Rebase
![alt text](image-9.png)
![alt text](image-8.png)

- change the base from C to E.

### Golden Rule of Rebase
![alt text](image-10.png)
- Don't make ur code in-between the master branch.

### Cherry-pick
![alt text](image-11.png)
![alt text](image-12.png)

# Tags
![alt text](image-13.png)

- create a tag `git tag <tag name>`
- compact note to tag a commit
- You will be able to see tags in git graph.
- list all tags => list all tag `git tag --all`.
- You should commit and push to see the tags in the remote repository.

#### Example
- `git checkout <tag>`

# stashing
![alt text](image-14.png)

- To bring the stash back `git stash apply <name of stash>`

# Remotes
![alt text](image-15.png)
- To delete remote => `git remote remove <name of remote(origin organically)>`
- U lost the account/repo then change the remote u will have all the history of the project.
