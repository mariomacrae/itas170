Original block:
# The study site

<<<<<<< HEAD
The study site is a set of notes served by nginx, written by the whole class.
=======
The study site is the ITAS 170 notes, one page per tool, served from our own Docker host.
>>>>>>> ben-describe

## Running it

    docker compose up -d

## Contributors

- Ana
- Ben

* e08ba88 (ana-describe) Describe the site properly
| * 70d6a33 (ben-describe) Describe the site, add Ben
|/  


I kept ben's line because it sounded more accurate. He mentioned using Docker, and there was a docker compose line. 

Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.

Git did not complain about the -Ben line because the conflicting edit is in the first paragraph and the -Ben line is farther away. 
