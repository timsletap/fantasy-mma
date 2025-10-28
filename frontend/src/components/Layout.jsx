import { Link, useLocation } from 'react-router-dom'
import { Menu, X, BarChart3, Calendar, Users, Search } from 'lucide-react'
import { useState } from 'react'

function Layout({ children }) {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false)
  const location = useLocation()

  const navigation = [
    { name: 'Home', href: '/', icon: BarChart3 },
    { name: 'Fighters', href: '/fighters', icon: Users },
    { name: 'Events', href: '/events', icon: Calendar },
    { name: 'Search', href: '/search', icon: Search },
  ]

  const isActive = (path) => location.pathname === path

  return (
    <div className="min-h-screen bg-mma-black flex flex-col">
      {/* Navigation */}
      <nav className="border-b border-mma-red/30 bg-mma-blackLight/50 backdrop-blur-sm sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            {/* Logo */}
            <Link to="/" className="flex items-center space-x-2 group">
              <div className="text-mma-red text-2xl font-bold tracking-tight">
                MMA<span className="text-white">FANTASY</span>
              </div>
              <div className="w-1 h-1 bg-mma-red rounded-full group-hover:glow-sm transition-all" />
            </Link>

            {/* Desktop Navigation */}
            <div className="hidden md:flex items-center space-x-1">
              {navigation.map((item) => {
                const Icon = item.icon
                return (
                  <Link
                    key={item.name}
                    to={item.href}
                    className={`
                      flex items-center space-x-2 px-4 py-2 rounded-lg transition-all
                      ${isActive(item.href)
                        ? 'bg-mma-red/20 text-mma-red'
                        : 'text-gray-300 hover:text-white hover:bg-mma-gray/50'}
                    `}
                  >
                    <Icon className="w-4 h-4" />
                    <span className="font-medium">{item.name}</span>
                  </Link>
                )
              })}
            </div>

            {/* Mobile menu button */}
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="md:hidden text-gray-300 hover:text-white"
            >
              {mobileMenuOpen ? <X size={24} /> : <Menu size={24} />}
            </button>
          </div>
        </div>

        {/* Mobile Navigation */}
        {mobileMenuOpen && (
          <div className="md:hidden border-t border-mma-gray">
            <div className="px-4 py-3 space-y-1">
              {navigation.map((item) => {
                const Icon = item.icon
                return (
                  <Link
                    key={item.name}
                    to={item.href}
                    onClick={() => setMobileMenuOpen(false)}
                    className={`
                      flex items-center space-x-3 px-4 py-3 rounded-lg transition-all
                      ${isActive(item.href)
                        ? 'bg-mma-red/20 text-mma-red'
                        : 'text-gray-300 hover:text-white hover:bg-mma-gray/50'}
                    `}
                  >
                    <Icon className="w-5 h-5" />
                    <span className="font-medium">{item.name}</span>
                  </Link>
                )
              })}
            </div>
          </div>
        )}
      </nav>

      {/* Main Content */}
      <main className="flex-1">
        {children}
      </main>

      {/* Footer */}
      <footer className="border-t border-mma-gray bg-mma-blackLight py-8 mt-auto">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <div className="text-mma-red text-xl font-bold">
              MMA<span className="text-white">FANTASY</span>
            </div>
            <p className="text-gray-400 text-sm mt-4 md:mt-0">
              © 2024 MMA Fantasy Platform. All data sourced from publicly available information.
            </p>
          </div>
        </div>
      </footer>
    </div>
  )
}

export default Layout

