{ pkgs }: {
  deps = [
    pkgs.python311
    pkgs.python311Packages.pip
    pkgs.python311Packages.flask
    pkgs.python311Packages.pdfplumber
    pkgs.python311Packages.PyPDF2
  ];
}
