%global debug_package %{nil}

%bcond test 0

Name:           fasths
Version:        0.5.0
Release:        0.7%{?dist}.rc.1
Summary:        A strict Haskell dialect

License:        Apache-2.0
URL:            https://fasths-lang.github.io/FastHs/
Source0:        https://github.com/fasths-lang/FastHs/archive/refs/tags/v0.5.0-rc.1.tar.gz

BuildRequires:  clang
BuildRequires:  python3-z3
Requires:       clang
Requires:       llvm
Requires:       python3-z3


%description
FastHs checks your effect signatures, compiles with LLVM and
verifies stack bounds after linking.


%prep
%autosetup -n FastHs-%{version}-rc.1


%build
%make_build


%install
%global fasthsdir %{_libdir}/fasths
mkdir -p %{buildroot}/%{_bindir}
mkdir -p %{buildroot}/%{fasthsdir}/{bin,lib}
for i in fhs fhsfmt fhsi fhsls; do
    cp -p bin/$i %{buildroot}/%{fasthsdir}/bin
    cat > %{buildroot}/%{_bindir}/$i <<EOF
#!/bin/sh
set -eu
FASTHS_DIR=%{fasthsdir}
export FASTHS_DIR
exec "\$FASTHS_DIR/bin/$i" "\$@"
EOF
    chmod 0755 %{buildroot}/%{_bindir}/$i
done
cp -pr lib native rt tools %{buildroot}/%{fasthsdir}


%check
%{buildroot}/%{fasthsdir}/bin/fhsi -e "6*7"
%if %{with test}
make test
%endif


%files
%license LICENSE NOTICE
%doc README.md
%doc docs
%{_bindir}/fhs
%{_bindir}/fhsfmt
%{_bindir}/fhsi
%{_bindir}/fhsls
%{fasthsdir}


%changelog
* Fri Dec 25 2026 Jens Petersen <petersen@redhat.com>
- initial package
