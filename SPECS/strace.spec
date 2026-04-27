Name:           strace
Version:        6.18
Release:        1%{?dist}
Summary:        System call tracer
Summary(ru):    Отслеживание системных вызовов
License:        LGPL-2.1-or-later AND GPL-2.0-or-later AND GPL-3.0-or-later AND BSD-2-Clause AND BSD-3-Clause AND (GPL-1.0-or-later WITH Linux-syscall-note) AND (GPL-2.0-or-later WITH Linux-syscall-note) AND (GPL-2.0-only WITH Linux-syscall-note) AND (LGPL-2.0-or-later WITH Linux-syscall-note) AND (LGPL-2.1-or-later WITH Linux-syscall-note) AND ((GPL-2.0-only WITH Linux-syscall-note) OR Linux-OpenIB) AND ((GPL-2.0-only WITH Linux-syscall-note) OR MIT) AND ((GPL-2.0-or-later WITH Linux-syscall-note) OR BSD-3-Clause) AND ISC AND X11 AND FSFAP AND FSFUL AND FSFULLR AND FSFULLRWD
URL:            https://strace.io/

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://strace.io/files/%{version}/%{name}-%{version}.tar.xz

BuildRequires:  gcc
BuildRequires:  gzip
BuildRequires:  libacl-devel
BuildRequires:  libaio-devel

%description
strace intercepts and records system calls and signals made by a running process.
It prints each system call, its arguments, and return values, making it useful for
debugging, troubleshooting, and security analysis.

%description -l ru
strace перехватывает и записывает системные вызовы и сигналы, выполняемые запущенным процессом.
Он выводит каждый системный вызов, его аргументы и возвращаемые значения, что делает его полезным
для отладки, диагностики и анализа безопасности.

%package        graph
Summary:        Graphical interface for the strace system call debugger
Summary(ru):    Графический интерфейс для отладчика системных вызовов strace
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-graph
The %{name}-graph subpackage provides a helper tool for visualizing strace output.
It helps to represent traces in a more convenient form for analysis.

%description -l ru -n %{name}-graph
Подпакет %{name}-graph содержит инструмент для визуализации вывода strace.
Он помогает представить трассировки в более удобном для анализа виде.

%prep
%autosetup -p1

%build
%ifarch aarch64
%configure --disable-mpers
%else
%configure --enable-mpers=check
%endif
%make_build %{?_smp_mflags}

%install
[ %{buildroot} != "/" ] && rm -rf %{buildroot}/*
%make_install %{?_smp_mflags}
install -m 0755 -D src/strace-graph %{buildroot}%{_bindir}/strace-graph

%check
make -k check %{?_smp_mflags}

%clean
rm -rf %{buildroot}

%files
%defattr(-,root,root,-)
%{_bindir}/strace
%{_bindir}/strace-log-merge
%{_mandir}/man1/*

%files -n %{name}-graph
%defattr(-,root,root,-)
%{_bindir}/strace-graph

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 6.18-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
