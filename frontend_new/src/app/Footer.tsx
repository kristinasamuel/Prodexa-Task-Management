const Footer = () => {
  return (
    <footer className="bg-gradient-to-r from-gray-900 via-gray-800 to-emerald-900 mt-auto">
      <div className="max-w-7xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
        <div className="text-center">
          <h3 className="text-2xl font-bold uppercase bg-gradient-to-r from-emerald-400 to-teal-400 bg-clip-text text-transparent mb-4">
            Prodexa
          </h3>
          <p className="text-base text-gray-300">
            © {new Date().getFullYear()} Prodexa. All rights reserved.
          </p>
          <p className="mt-4 text-base text-gray-300">
            Built by Kristina – Agentic AI Developer
          </p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
