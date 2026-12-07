%define module	typing
Name:           python-%{module}
Version:	3.10.0.0
Release:	2
Summary:        Typing defines a standard notation for type annotations
Group:          Development/Python
License:        Python
URL:            https://pypi.python.org/pypi/typing
Source0:	https://files.pythonhosted.org/packages/b0/1b/835d4431805939d2996f8772aca1d2313a57e8860fec0e48e8e7dfe3a477/typing-3.10.0.0.tar.gz
BuildArch:      noarch
BuildRequires:	pkgconfig(python)
BuildRequires:	python-setuptools

%description
Typing defines a standard notation for Python function and variable type
annotations. The notation can be used for documenting code in a concise,
standard format, and it has been designed to also be used by static and runtime
type checkers, static analyzers, IDEs and other tools.

%prep
%setup -q -c
mv %{module}-%{version} python

%build
pushd python
python setup.py build
popd

%install
pushd python
python setup.py install --root=%{buildroot}
popd

%files
%{python_sitelib}/typing*
%{python_sitelib}/__pycache__/typing.*.pyc
