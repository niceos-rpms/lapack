# RU: Отключаем debuginfo: в процессе сборки debuginfo/strip пропадают пользовательские символы с суффиксом 64_.
# EN: Disable debuginfo: during debuginfo/strip, user symbols with the 64_ suffix may be lost.
%global debug_package %{nil}

%global shortver  3
%global mediumver %{shortver}.12

%if 0%{?__isa_bits:0}%{!?__isa_bits:32} == 64
%global arch64 1
%else
%global arch64 0
%endif

Name:           lapack
Version:        %{mediumver}.0
Release:        1%{?dist}
Summary:        Numerical linear algebra libraries
Summary(ru):    Библиотеки численной линейной алгебры
License:        BSD-3-Clause-Open-MPI
URL:            http://www.netlib.org/lapack/

Source0:        https://github.com/Reference-LAPACK/lapack/archive/v%{version}.tar.gz
Source1:        http://www.netlib.org/lapack/manpages.tgz
Source2:        http://www.netlib.org/lapack/lapackqref.ps
Source3:        http://www.netlib.org/blas/blasqr.ps

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# https://github.com/Reference-LAPACK/lapack/pull/959
Patch0:         lapack-3.12.0-fix-dmd-issues.patch

BuildRequires:  binutils
BuildRequires:  cmake
BuildRequires:  gawk
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gfortran
BuildRequires:  make

Requires:       blas%{?isa} = %{version}-%{release}

%global _description_lapack_en %{expand:
LAPACK (Linear Algebra PACKage) is a standard library for numerical linear algebra.
It provides routines for solving systems of linear equations, least-squares problems,
eigenvalue problems, and singular value problems, as well as associated factorizations.
LAPACK can handle dense and banded matrices (not general sparse matrices).
It provides real and complex routines in single and double precision and is coded in Fortran.
}

%global _description_lapack_ru %{expand:
LAPACK (Linear Algebra PACKage) — стандартная библиотека численной линейной алгебры.
Она предоставляет подпрограммы для решения систем линейных уравнений, задач наименьших квадратов,
задач на собственные значения и сингулярные значения, а также связанных с ними разложений матриц.
LAPACK работает с плотными и ленточными матрицами (не с общими разреженными).
Доступны вещественные и комплексные процедуры одинарной и двойной точности; код написан на Fortran.
}

%global _description_blas_en %{expand:
BLAS (Basic Linear Algebra Subprograms) is a standard library providing basic algorithms for numerical linear algebra.
}

%global _description_blas_ru %{expand:
BLAS (Basic Linear Algebra Subprograms) — стандартная библиотека базовых подпрограмм численной линейной алгебры.
}

%description
%{_description_lapack_en}

%description -l ru
%{_description_lapack_ru}

%package devel
Summary:        LAPACK development libraries
Summary(ru):    Библиотеки разработки LAPACK
Requires:       %{name}%{?isa} = %{version}-%{release}
Requires:       blas-devel%{?isa} = %{version}-%{release}
%if 0%{?arch64}
Requires:       %{name}64%{?isa} = %{version}-%{release}
Requires:       %{name}64_%{?isa} = %{version}-%{release}
%endif

%description -n %{name}-devel
Development files for LAPACK (shared libraries, headers, pkgconfig and CMake configs).

%description -l ru -n %{name}-devel
Файлы разработки LAPACK (разделяемые библиотеки, заголовки, pkgconfig и конфигурации CMake).

%package static
Summary:        LAPACK static libraries
Summary(ru):    Статические библиотеки LAPACK
Requires:       lapack-devel%{?isa} = %{version}-%{release}

%description -n %{name}-static
Static libraries for LAPACK.

%description -l ru -n %{name}-static
Статические библиотеки LAPACK.

%package -n blas
Summary:        Basic Linear Algebra Subprograms library
Summary(ru):    Библиотека BLAS

%description -n blas
%{_description_blas_en}

%description -l ru -n blas
%{_description_blas_ru}

%package -n blas-devel
Summary:        BLAS development libraries
Summary(ru):    Библиотеки разработки BLAS
Requires:       blas%{?isa} = %{version}-%{release}
# Requires:       gcc-gfortran
%if 0%{?arch64}
Requires:       blas64%{?isa} = %{version}-%{release}
Requires:       blas64_%{?isa} = %{version}-%{release}
%endif

%description -n blas-devel
Development files for BLAS (shared libraries, headers, pkgconfig and CMake configs).

%description -l ru -n blas-devel
Файлы разработки BLAS (разделяемые библиотеки, заголовки, pkgconfig и конфигурации CMake).

%package -n blas-static
Summary:        BLAS static libraries
Summary(ru):    Статические библиотеки BLAS
Requires:       blas-devel%{?isa} = %{version}-%{release}

%description -n blas-static
Static libraries for BLAS.

%description -l ru -n blas-static
Статические библиотеки BLAS.

%if 0%{?arch64}
%package -n lapack64
Summary:        Numerical linear algebra libraries (INTEGER*8)
Summary(ru):    Библиотеки численной линейной алгебры (INTEGER*8)
Requires:       blas64%{?isa} = %{version}-%{release}

%description -n lapack64
%{_description_lapack_en}
This build uses 64-bit INTEGER (ILP64).

%description -l ru -n lapack64
%{_description_lapack_ru}
Эта сборка использует 64-битные INTEGER (ILP64).

%package -n blas64
Summary:        BLAS library (INTEGER*8)
Summary(ru):    Библиотека BLAS (INTEGER*8)

%description -n blas64
%{_description_blas_en}
This build uses 64-bit INTEGER (ILP64).

%description -l ru -n blas64
%{_description_blas_ru}
Эта сборка использует 64-битные INTEGER (ILP64).

%package -n lapack64_
Summary:        Numerical linear algebra libraries (INTEGER*8, suffix)
Summary(ru):    Библиотеки численной линейной алгебры (INTEGER*8, суффикс)
Requires:       blas64_%{?isa} = %{version}-%{release}

%description -n lapack64_
%{_description_lapack_en}
This build uses 64-bit INTEGER (ILP64) and adds a symbol name suffix.

%description -l ru -n lapack64_
%{_description_lapack_ru}
Эта сборка использует 64-битные INTEGER (ILP64) и добавляет суффикс к именам символов.

%package -n blas64_
Summary:        BLAS library (INTEGER*8, suffix)
Summary(ru):    Библиотека BLAS (INTEGER*8, суффикс)

%description -n blas64_
%{_description_blas_en}
This build uses 64-bit INTEGER (ILP64) and adds a symbol name suffix.

%description -l ru -n blas64_
%{_description_blas_ru}
Эта сборка использует 64-битные INTEGER (ILP64) и добавляет суффикс к именам символов.
%endif

%prep
%autosetup -p1 -n %{name}-%{version}
%setup -q -D -T -a 1 -n %{name}-%{version}

mkdir -p manpages
mv man/ manpages/

# RU: Чистим «мусор» от macOS.
# EN: Clean up macOS "junk" files.
rm -rf manpages/man/man3/.*.3

%build
%global common_flags -DCMAKE_SKIP_RPATH:BOOL=ON -DBUILD_DEPRECATED=ON -DLAPACKE=ON -DLAPACKE_WITH_TMG=ON -DCBLAS=ON

# RU: Обычные shared.
# EN: Regular shared build.
%cmake %{common_flags} -DBUILD_SHARED_LIBS=ON
%cmake_build
mv %_vpath_builddir %_vpath_builddir-SHARED

# RU: Обычные static.
# EN: Regular static build.
%cmake %{common_flags} -DBUILD_SHARED_LIBS=OFF
%cmake_build
mv %_vpath_builddir %_vpath_builddir-STATIC

%if 0%{?arch64}
# RU: 64-bit INTEGER shared.
# EN: 64-bit INTEGER shared build.
%cmake %{common_flags} -DBUILD_SHARED_LIBS=ON -DBUILD_INDEX64=ON
%cmake_build
mv %_vpath_builddir %_vpath_builddir-SHARED64

# RU: 64-bit INTEGER static.
# EN: 64-bit INTEGER static build.
%cmake %{common_flags} -DBUILD_SHARED_LIBS=OFF -DBUILD_INDEX64=ON
%cmake_build
mv %_vpath_builddir %_vpath_builddir-STATIC64

# RU: 64-bit INTEGER с суффиксом имён символов (64_).
# EN: 64-bit INTEGER with symbol name suffix (64_).
sed -i 's|64"|64_"|g' CMakeLists.txt
%cmake %{common_flags} -DBUILD_SHARED_LIBS=ON -DBUILD_INDEX64=ON
%cmake_build
mv %_vpath_builddir %_vpath_builddir-SHARED64SUFFIX

%cmake %{common_flags} -DBUILD_SHARED_LIBS=OFF -DBUILD_INDEX64=ON
%cmake_build
mv %_vpath_builddir %_vpath_builddir-STATIC64SUFFIX

# RU: Возвращаем исходное состояние.
# EN: Restore original state.
sed -i 's|64_"|64"|g' CMakeLists.txt
%endif

cp -p %{SOURCE2} lapackqref.ps
cp -p %{SOURCE3} blasqr.ps

%install
%if 0%{?arch64}
for t in SHARED STATIC SHARED64 STATIC64; do
%else
for t in SHARED STATIC; do
%endif
  mv %_vpath_builddir-$t %_vpath_builddir
  %cmake_install
  mv %_vpath_builddir %_vpath_builddir-$t
done

%if 0%{?arch64}
# RU: Устанавливаем сборки с суффиксом 64_.
# EN: Install builds with the 64_ suffix.
sed -i 's|64"|64_"|g' CMakeLists.txt
for t in SHARED64SUFFIX STATIC64SUFFIX; do
  mv %_vpath_builddir-$t %_vpath_builddir
  %cmake_install
  mv %_vpath_builddir %_vpath_builddir-$t
done

pushd %{buildroot}%{_libdir}

# RU: Исправляем символы в shared-библиотеках (добавляем суффикс 64_).
# EN: Fix symbols in shared libraries (add 64_ suffix).
for name in blas cblas lapack lapacke; do
  readelf -Ws lib${name}64_.so.%{version} \
    | awk '{print $8}' \
    | grep -v -E '^(Name|GLIBC|GFORTRAN)' \
    | while read -r sym; do
        echo "$sym" "${sym}64_"
      done > ${name}-suffix.def.dirty
  sort -n ${name}-suffix.def.dirty | uniq > ${name}-suffix.def
  objcopy --redefine-syms ${name}-suffix.def \
    lib${name}64_.so.%{version} lib${name}64_.so.%{version}.fixed
  rm -f lib${name}64_.so.%{version}
  mv lib${name}64_.so.%{version}.fixed lib${name}64_.so.%{version}
done

# RU: Исправляем символы в static-библиотеках (добавляем суффикс 64_).
# EN: Fix symbols in static libraries (add 64_ suffix).
for name in blas cblas lapack lapacke; do
  nm lib${name}64_.a | grep " T " | awk '{print $3}' \
    | while read -r sym; do
        echo "$sym" "${sym}64_"
      done > ${name}-static-suffix.def.dirty
  sort -n ${name}-static-suffix.def.dirty | uniq > ${name}-static-suffix.def
  objcopy --redefine-syms ${name}-static-suffix.def \
    lib${name}64_.a lib${name}64_.a.fixed
  rm -f lib${name}64_.a
  mv lib${name}64_.a.fixed lib${name}64_.a
done

popd

# RU: Чистим временные def-файлы.
# EN: Clean up temporary .def files.
rm -f %{buildroot}%{_libdir}/*.def*

# RU: Возвращаем исходное состояние.
# EN: Restore original state.
sed -i 's|64_"|64"|g' CMakeLists.txt
%endif

install -d -m 0755 %{buildroot}%{_mandir}/man3

# RU: Manpages для BLAS.
# EN: Manpages for BLAS.
pushd manpages/
mkdir -p blas/man/man3
pushd man/man3
mv caxpy.f.3 caxpy.3 ccopy.f.3 ccopy.3 cdotc.f.3 cdotc.3 cdotu.f.3 cdotu.3 cgbmv.f.3 cgbmv.3 \
cgemm.f.3 cgemm.3 cgemv.f.3 cgemv.3 cgerc.f.3 cgerc.3 cgeru.f.3 cgeru.3 chbmv.f.3 chbmv.3 \
chemm.f.3 chemm.3 chemv.f.3 chemv.3 cher.f.3 cher.3 cher2.f.3 cher2.3 cher2k.f.3 cher2k.3 \
cherk.f.3 cherk.3 chpmv.f.3 chpmv.3 chpr.f.3 chpr.3 chpr2.f.3 chpr2.3 \
cscal.f.3 cscal.3 csrot.f.3 csrot.3 csscal.f.3 csscal.3 cswap.f.3 cswap.3 csymm.f.3 \
csymm.3 csyr2k.f.3 csyr2k.3 csyrk.f.3 csyrk.3 ctbmv.f.3 ctbmv.3 ctbsv.f.3 ctbsv.3 ctpmv.f.3 \
ctpmv.3 ctpsv.f.3 ctpsv.3 ctrmm.f.3 ctrmm.3 ctrmv.f.3 ctrmv.3 ctrsm.f.3 ctrsm.3 ctrsv.f.3 \
ctrsv.3 dasum.f.3 dasum.3 daxpy.f.3 daxpy.3 dcabs1.f.3 dcabs1.3 dcopy.f.3 dcopy.3 ddot.f.3 \
ddot.3 dgbmv.f.3 dgbmv.3 dgemm.f.3 dgemm.3 dgemv.f.3 dgemv.3 dger.f.3 dger.3 \
drot.f.3 drot.3 drotm.f.3 drotm.3 drotmg.f.3 drotmg.3 dsbmv.f.3 \
dsbmv.3 dscal.f.3 dscal.3 dsdot.f.3 dsdot.3 dspmv.f.3 dspmv.3 dspr.f.3 dspr.3 dspr2.f.3 \
dspr2.3 dswap.f.3 dswap.3 dsymm.f.3 dsymm.3 dsymv.f.3 dsymv.3 dsyr.f.3 dsyr.3 dsyr2.f.3 \
dsyr2.3 dsyr2k.f.3 dsyr2k.3 dsyrk.f.3 dsyrk.3 dtbmv.f.3 dtbmv.3 dtbsv.f.3 dtbsv.3 dtpmv.f.3 \
dtpmv.3 dtpsv.f.3 dtpsv.3 dtrmm.f.3 dtrmm.3 dtrmv.f.3 dtrmv.3 dtrsm.f.3 dtrsm.3 dtrsv.f.3 \
dtrsv.3 dzasum.f.3 dzasum.3 icamax.f.3 icamax.3 idamax.f.3 idamax.3 \
isamax.f.3 isamax.3 izamax.f.3 izamax.3 lsame.3 sasum.f.3 sasum.3 saxpy.f.3 saxpy.3 \
scabs1.f.3 scabs1.3 scasum.f.3 scasum.3 scopy.f.3 scopy.3 sdot.f.3 sdot.3 \
sdsdot.f.3 sdsdot.3 sgbmv.f.3 sgbmv.3 sgemm.f.3 sgemm.3 sgemv.f.3 sgemv.3 sger.f.3 sger.3 \
srot.f.3 srot.3 srotm.f.3 srotm.3 srotmg.f.3 srotmg.3 \
ssbmv.f.3 ssbmv.3 sscal.f.3 sscal.3 sspmv.f.3 sspmv.3 sspr.f.3 sspr.3 sspr2.f.3 sspr2.3 \
sswap.f.3 sswap.3 ssymm.f.3 ssymm.3 ssymv.f.3 ssymv.3 ssyr.f.3 ssyr.3 ssyr2.f.3 ssyr2.3 \
ssyr2k.f.3 ssyr2k.3 ssyrk.f.3 ssyrk.3 stbmv.f.3 stbmv.3 stbsv.f.3 stbsv.3 stpmv.f.3 stpmv.3 \
stpsv.f.3 stpsv.3 strmm.f.3 strmm.3 strmv.f.3 strmv.3 strsm.f.3 strsm.3 strsv.f.3 strsv.3 \
xerbla.3 xerbla_array.3 zaxpy.f.3 zaxpy.3 zcopy.f.3 zcopy.3 \
zdotc.f.3 zdotc.3 zdotu.f.3 zdotu.3 zdrot.f.3 zdrot.3 zdscal.f.3 zdscal.3 zgbmv.f.3 zgbmv.3 \
zgemm.f.3 zgemm.3 zgemv.f.3 zgemv.3 zgerc.f.3 zgerc.3 zgeru.f.3 zgeru.3 zhbmv.f.3 zhbmv.3 \
zhemm.f.3 zhemm.3 zhemv.f.3 zhemv.3 zher.f.3 zher.3 zher2.f.3 zher2.3 zher2k.f.3 zher2k.3 \
zherk.f.3 zherk.3 zhpmv.f.3 zhpmv.3 zhpr.f.3 zhpr.3 zhpr2.f.3 zhpr2.3 \
zscal.f.3 zscal.3 zswap.f.3 zswap.3 zsymm.f.3 zsymm.3 zsyr2k.f.3 zsyr2k.3 zsyrk.f.3 zsyrk.3 \
ztbmv.f.3 ztbmv.3 ztbsv.f.3 ztbsv.3 ztpmv.f.3 ztpmv.3 ztpsv.f.3 ztpsv.3 ztrmm.f.3 ztrmm.3 \
ztrmv.f.3 ztrmv.3 ztrsm.f.3 ztrsm.3 ztrsv.f.3 ztrsv.3 ../../blas/man/man3
popd
popd

find manpages/blas/man/man3 -type f -printf "%{_mandir}/man3/%f*\n" > blasmans

# RU: Удаляем «странные» man-страницы.
# EN: Remove "weird" man pages.
rm -rf manpages/man/man3/_Users_julie* || :

# RU: Переименовываем конфликтующие man-страницы.
# EN: Rename conflicting man pages.
mv manpages/man/man3/isnan.3 manpages/man/man3/lapack-isnan.3

find manpages/man/man3 -type f -printf "%{_mandir}/man3/%f*\n" > lapackmans

cp -f manpages/blas/man/man3/* %{buildroot}%{_mandir}/man3/
cp -f manpages/man/man3/* %{buildroot}%{_mandir}/man3/

%ldconfig_scriptlets
%ldconfig_scriptlets -n blas

%if 0%{?arch64}
%ldconfig_scriptlets -n lapack64
%ldconfig_scriptlets -n lapack64_

%ldconfig_scriptlets -n blas64
%ldconfig_scriptlets -n blas64_
%endif

%files -f lapackmans
%license LICENSE
%doc README.md lapackqref.ps
%attr(0755,root,root) %{_libdir}/liblapack.so.*
%attr(0755,root,root) %{_libdir}/liblapacke.so.*
%attr(0755,root,root) %{_libdir}/libtmglib.so.*

%files -n %{name}-devel
%{_includedir}/lapack*.h
%{_libdir}/liblapack.so
%{_libdir}/liblapacke.so
%{_libdir}/libtmglib.so
%{_libdir}/cmake/lapack-*
%{_libdir}/cmake/lapacke-*
%{_libdir}/pkgconfig/lapack.pc
%{_libdir}/pkgconfig/lapacke.pc
%if 0%{?arch64}
%{_libdir}/liblapack64.so
%{_libdir}/liblapacke64.so
%{_libdir}/libtmglib64.so
%{_libdir}/cmake/lapack64-*
%{_libdir}/cmake/lapacke64-*
%{_libdir}/pkgconfig/lapack64.pc
%{_libdir}/pkgconfig/lapacke64.pc
%{_libdir}/liblapack64_.so
%{_libdir}/liblapacke64_.so
%{_libdir}/libtmglib64_.so
%{_libdir}/cmake/lapack64_-*
%{_libdir}/cmake/lapacke64_-*
%{_libdir}/pkgconfig/lapack64_.pc
%{_libdir}/pkgconfig/lapacke64_.pc
%endif

%files -n %{name}-static
%{_libdir}/liblapack.a
%{_libdir}/liblapacke.a
%{_libdir}/libtmglib.a
%if 0%{?arch64}
%{_libdir}/liblapack64.a
%{_libdir}/liblapack64_.a
%{_libdir}/liblapacke64.a
%{_libdir}/liblapacke64_.a
%{_libdir}/libtmglib64.a
%{_libdir}/libtmglib64_.a
%endif

%files -n blas -f blasmans
%license LICENSE
%doc blasqr.ps
%attr(0755,root,root) %{_libdir}/libblas.so.*
%attr(0755,root,root) %{_libdir}/libcblas.so.*

%files -n blas-devel
%{_includedir}/cblas*.h
%{_libdir}/libblas.so
%{_libdir}/libcblas.so
%{_libdir}/cmake/cblas-*
%{_libdir}/pkgconfig/blas.pc
%{_libdir}/pkgconfig/cblas.pc
%if 0%{?arch64}
%{_libdir}/libblas64.so
%{_libdir}/libcblas64.so
%{_libdir}/cmake/cblas64*
%{_libdir}/pkgconfig/blas64.pc
%{_libdir}/pkgconfig/cblas64.pc
%{_libdir}/libblas64_.so
%{_libdir}/libcblas64_.so
%{_libdir}/pkgconfig/blas64_.pc
%{_libdir}/pkgconfig/cblas64_.pc
%endif

%files -n blas-static
%{_libdir}/libblas.a
%{_libdir}/libcblas.a
%if 0%{?arch64}
%{_libdir}/libblas64.a
%{_libdir}/libcblas64.a
%{_libdir}/libblas64_.a
%{_libdir}/libcblas64_.a
%endif

%if 0%{?arch64}
%files -n blas64
%license LICENSE
%attr(0755,root,root) %{_libdir}/libblas64.so.*
%attr(0755,root,root) %{_libdir}/libcblas64.so.*

%files -n lapack64
%license LICENSE
%doc README.md
%attr(0755,root,root) %{_libdir}/liblapack64.so.*
%attr(0755,root,root) %{_libdir}/liblapacke64.so.*
%attr(0755,root,root) %{_libdir}/libtmglib64.so.*

%files -n blas64_
%license LICENSE
%attr(0755,root,root) %{_libdir}/libblas64_.so.*
%attr(0755,root,root) %{_libdir}/libcblas64_.so.*

%files -n lapack64_
%license LICENSE
%doc README.md
%attr(0755,root,root) %{_libdir}/liblapack64_.so.*
%attr(0755,root,root) %{_libdir}/liblapacke64_.so.*
%attr(0755,root,root) %{_libdir}/libtmglib64_.so.*
%endif

%changelog
* Thu Jan 08 2026 NiceOS Team <niceos@ncsgp.ru> - 3.12.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
