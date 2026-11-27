#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_without	tests	# unit tests

%define 	module	scripttest
Summary:	Helper to test command-line scripts
Summary(pl.UTF-8):	Moduł pomocniczy do testowania skryptów linii poleceń
Name:		python3-%{module}
Version:	3.0
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/scripttest/
Source0:	https://files.pythonhosted.org/packages/source/s/scripttest/%{module}-%{version}.tar.gz
# Source0-md5:	6d1b0e88ab387ce89d6699e04ab6f571
URL:		https://pypi.org/project/scripttest/
BuildRequires:	python3-build
BuildRequires:	python3-flit_core >= 3.11
BuildRequires:	python3-flit_core < 5
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.8
%if %{with tests}
BuildRequires:	python3-pytest
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%if %{with doc}
BuildRequires:	sphinx-pdg-3
%endif
Requires:	python3-modules >= 1:3.8
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
scripttest is a library to help you test your interactive command-line
applications.

With it you can easily run the command (in a subprocess) and see the
output (stdout, stderr) and any file modifications.

%description -l pl.UTF-8
scripttest to biblioteka pomagająca testować interaktywne aplikacje
linii poleceń.

Przy jej użyciu mozna łatwo uruchamiać polecenia (w podprocesie) i
sprawdzać wyjście (stdout, stderr) oraz zmiany dowolnych plików.

%package apidocs
Summary:	API documentation for Python scripttest module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona scripttest
Group:		Documentation

%description apidocs
API documentation for Python scripttest module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona scripttest.

%prep
%setup -q -n %{module}-%{version}

%build
%py3_build_pyproject

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
%{__python3} -m pytest tests
%endif

%if %{with doc}
sphinx-build-3 -b html docs docs/_build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.rst
%{py3_sitescriptdir}/scripttest
%{py3_sitescriptdir}/scripttest-%{version}.dist-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/{_modules,_static,modules,*.html,*.js}
%endif
