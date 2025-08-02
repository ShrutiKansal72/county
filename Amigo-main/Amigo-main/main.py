import os 

def make_commit(days: int):
    if days < 1:
        # push
        return os.system('git push')
    else:
        dates = f'{days} days ago'

        with open('data.txt', 'a') as file:
            file.write(f'{dates}\n')

            # staging all files
            os.system('git add .')  # Add all files in the current directory

            # commit
            os.system('git commit --date "' + dates + '" -m "First Commit"')

            make_commit(days - 1)  # Call recursively without returning

# Call the function to start the commits
make_commit(365)