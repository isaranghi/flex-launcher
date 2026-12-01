# RPM recipe for Flex Launcher, built from upstream release archives by .github/workflows/upstream-rpm.yml.
# The workflow passes upstream_version (e.g. 2.2) and build_number (the run number); defaults keep tools like builddep working.
%{!?upstream_version:%global upstream_version 0}
%{!?build_number:%global build_number 0}

# Upstream's CMake strips the binary itself (-s), so there is no debug info to split into a -debuginfo package.
%global debug_package %{nil}

Name:           flex-launcher
Version:        %{upstream_version}
Release:        %{build_number}%{?dist}
Summary:        Customizable HTPC application launcher
License:        Unlicense
URL:            https://github.com/complexlogic/flex-launcher
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  cmake
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(SDL2_image)
BuildRequires:  pkgconfig(SDL2_ttf)
BuildRequires:  pkgconfig(inih)

%description
Flex Launcher is a customizable application launcher for home theater PCs,
designed to be used with a remote control or game controller.

%prep
%autosetup

%build
# Fedora's %%cmake turns BUILD_SHARED_LIBS on; upstream builds its internal "platform" library statically into the program.
%cmake -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF
%cmake_build

%install
%cmake_install

%files
%license UNLICENSE
%doc README.md CHANGELOG
%{_bindir}/flex-launcher
%{_datadir}/flex-launcher/
%{_datadir}/applications/flex-launcher.desktop
%{_datadir}/icons/hicolor/48x48/apps/flex-launcher.png
%{_datadir}/icons/hicolor/scalable/apps/flex-launcher.svg
