import os
import sys
from setuptools import setup, find_namespace_packages
from fnmatch import fnmatchcase
from distutils.util import convert_path

standard_exclude = ('*.pyc', '*~', '.*', '*.bak', '*.swp*')
standard_exclude_directories = ('.*', 'CVS', '_darcs', './build', './dist', 'EGG-INFO', '*.egg-info')

def find_package_data(where='.', package='', exclude=standard_exclude, exclude_directories=standard_exclude_directories):
    out = {}
    stack = [(convert_path(where), '', package)]
    while stack:
        where, prefix, package = stack.pop(0)
        for name in os.listdir(where):
            fn = os.path.join(where, name)
            if os.path.isdir(fn):
                bad_name = False
                for pattern in exclude_directories:
                    if (fnmatchcase(name, pattern)
                        or fn.lower() == pattern.lower()):
                        bad_name = True
                        break
                if bad_name:
                    continue
                if os.path.isfile(os.path.join(fn, '__init__.py')):
                    if not package:
                        new_package = name
                    else:
                        new_package = package + '.' + name
                        stack.append((fn, '', new_package))
                else:
                    stack.append((fn, prefix + name + '/', package))
            else:
                bad_name = False
                for pattern in exclude:
                    if (fnmatchcase(name, pattern)
                        or fn.lower() == pattern.lower()):
                        bad_name = True
                        break
                if bad_name:
                    continue
                out.setdefault(package, []).append(prefix+name)
    return out

setup(name='docassemble.FeeWaiverRequest',
      version='1.2.4',
      description=('Fee Waiver Request'),
      long_description='# docassemble.FeeWaiverRequestMc20\r\n\r\nFee Waiver Request\r\n\r\n## Author\r\nBrett Harrison of Maverick & Mitchell LLC\r\n## Change log\r\n* 12/9/26   Add and edit fields to share MC97a with Name Change tool; try fix for pa_supplemental_security exceptions 1.2.4\r\n* 7/31/26   Remove "reconsider" on block to address exceptions in divorce tools; minor styling change on cover letter\r\n* 6/5/26    Update MC20; headings style change; prep for new embedded survey method; close loophole that allowed no public assistance selection; add code for confidential address tag for divorce/custody interviews; fix help language for divorce/custody interviews 1.2.2\r\n* 12/12/25  Update embed code; update formatting on instructions 1.2.1\r\n* 10/20/25  Make code compatible with Divorce/Custody suite 1.2.0\r\n* 4/3/25    adjust logic to accommodate 2nd Ottawa circ court; add message if no phone 1.1.1\r\n* 1/6/25    Add instructions; update language 1.1.0\r\n* 11/27/24  simplify e-filing language; make addresses display flush with left 1.0.3; language tweaks\r\n* 9/30/24   update cover sheet method and add new user survey 1.0.2\r\n* 8/26/24   small review screen and text fixes 1.0.1\r\n* 8/23/24   Preparing to go live, advance version to 1.0.0\r\nSept 2023   New, from Suffolk Weaver. Brett Harrison of Maverick & Mitchell LLC\r\n\r\n',
      long_description_content_type='text/markdown',
      author='Brett Harrison of Maverick & Mitchell LLC',
      author_email='harrison.brett.m@gmail.com',
      license='MIT',
      url='https://michiganlegalhelp.org',
      packages=find_namespace_packages(),
      install_requires=['docassemble.AssemblyLine @ git+https://github.com/SuffolkLITLab/docassemble-AssemblyLine.git@main', 'docassemble.GithubFeedbackForm @ git+https://github.com/SuffolkLitLab/docassemble-GithubFeedbackForm.git@main'],
      zip_safe=False,
      package_data=find_package_data(where='docassemble/FeeWaiverRequest/', package='docassemble.FeeWaiverRequest'),
     )
