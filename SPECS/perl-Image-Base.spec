Name:           perl-Image-Base
Version:        1.17
Release:        1%{?dist}
Summary:        Base class for loading, manipulating and saving images in Perl
Summary(ru):    Базовый класс для работы с изображениями в Perl
License:        LGPLv2+
URL:            https://metacpan.org/release/Image-Base
Source0:        https://cpan.metacpan.org/authors/id/K/KR/KRYDE/Image-Base-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

%{?perl_default_filter}

%description
Base class for loading, manipulating and saving images in Perl.

%description -l ru
Базовый класс для загрузки, обработки и сохранения изображений в Perl.

%prep
%autosetup -n Image-Base-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__make} pure_install DESTDIR=%{buildroot}

find %{buildroot} -type f -name perllocal.pod -delete
%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
find %{buildroot} -type d -empty -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%files -f %{name}.files
%doc README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.17-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
