'use client';

import React from 'react';
import { Zap, Package, Users, TrendingUp, ArrowRight, Star } from 'lucide-react';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-900 via-slate-800 to-slate-900 text-white">
      {/* Navigation Bar */}
      <nav className="fixed top-0 w-full bg-slate-900/95 backdrop-blur-sm border-b border-slate-700 z-40 overflow-hidden">
        <div className="max-w-6xl mx-auto px-3 sm:px-6 py-3 sm:py-4 flex items-center justify-between">
          <div className="flex items-center space-x-1.5 sm:space-x-2">
            <Zap className="text-blue-400 flex-shrink-0" size={24} />
            <span className="text-lg sm:text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent truncate">
              TechNova
            </span>
          </div>
          <div className="hidden md:flex items-center space-x-8">
            <a href="#features" className="text-slate-300 hover:text-white transition">
              Features
            </a>
            <a href="#products" className="text-slate-300 hover:text-white transition">
              Products
            </a>
            <a href="#about" className="text-slate-300 hover:text-white transition">
              About
            </a>
            <button className="bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 px-6 py-2 rounded-lg font-medium transition">
              Get Started
            </button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="pt-20 sm:pt-32 pb-12 sm:pb-20 px-3 sm:px-6 overflow-x-hidden">
        <div className="max-w-6xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 sm:gap-12 items-center">
            {/* Left Content */}
            <div className="space-y-6 sm:space-y-8">
              <div>
                <div className="inline-block bg-blue-500/10 border border-blue-500/30 px-3 sm:px-4 py-1.5 sm:py-2 rounded-full mb-3 sm:mb-4">
                  <span className="text-blue-300 text-xs sm:text-sm font-semibold">🚀 Next Generation Tech</span>
                </div>
                <h1 className="text-3xl sm:text-4xl lg:text-5xl xl:text-6xl font-bold leading-tight">
                  Transform Your World with
                  <span className="bg-gradient-to-r from-blue-400 via-purple-400 to-pink-400 bg-clip-text text-transparent">
                    {' '}TechNova
                  </span>
                </h1>
              </div>
              <p className="text-sm sm:text-base lg:text-lg text-slate-300 leading-relaxed">
                Experience cutting-edge innovation with our comprehensive suite of tech products and solutions. From smartphones to AI-powered devices, we're reshaping the future.
              </p>
              <div className="flex flex-col gap-3 sm:flex-row sm:gap-4">
                <button className="bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 px-6 sm:px-8 py-2.5 sm:py-3 rounded-lg font-semibold flex items-center justify-center gap-2 transition transform hover:scale-105 text-sm sm:text-base">
                  Explore Products
                  <ArrowRight size={20} />
                </button>
                <button className="border border-slate-400 hover:bg-slate-800 px-6 sm:px-8 py-2.5 sm:py-3 rounded-lg font-semibold transition text-sm sm:text-base">
                  Learn More
                </button>
              </div>
            </div>

            {/* Right Visual */}
            <div className="relative h-64 sm:h-80 lg:h-96 flex items-center justify-center">
              <div className="absolute inset-0 bg-gradient-to-r from-blue-500/20 to-purple-500/20 rounded-3xl blur-3xl"></div>
              <div className="relative bg-slate-800/50 border border-slate-700/50 rounded-2xl sm:rounded-3xl p-4 sm:p-8 backdrop-blur-sm w-full h-full">
                <div className="grid grid-cols-2 gap-3 sm:gap-4 h-full">
                  {[1, 2, 3, 4].map((i) => (
                    <div
                      key={i}
                      className="bg-gradient-to-br from-blue-500/10 to-purple-500/10 border border-blue-500/20 rounded-lg p-3 sm:p-4 h-full flex items-center justify-center"
                    >
                      <Package className="text-blue-400" size={24} />
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="py-12 sm:py-20 px-3 sm:px-6 bg-gradient-to-b from-transparent to-slate-800/30 overflow-x-hidden">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-10 sm:mb-16">
            <h2 className="text-2xl sm:text-3xl lg:text-4xl font-bold mb-2 sm:mb-4">Why Choose TechNova?</h2>
            <p className="text-slate-300 text-sm sm:text-base lg:text-lg">
              Industry-leading features designed for the modern world
            </p>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6 sm:gap-8">
            {[
              {
                icon: <Zap className="text-blue-400" size={28} />,
                title: 'Lightning Fast',
                description: 'Experience blazing-fast performance across all our devices and services.',
              },
              {
                icon: <Package className="text-purple-400" size={28} />,
                title: 'Innovative Design',
                description: 'Sleek, modern aesthetics combined with cutting-edge functionality.',
              },
              {
                icon: <TrendingUp className="text-pink-400" size={28} />,
                title: 'Future Ready',
                description: 'Built to evolve with tomorrow\'s technology needs.',
              },
            ].map((feature, idx) => (
              <div
                key={idx}
                className="bg-slate-800/50 border border-slate-700/50 rounded-xl p-6 sm:p-8 hover:border-blue-500/50 transition group"
              >
                <div className="mb-4 p-2.5 sm:p-3 bg-slate-700/50 rounded-lg w-fit group-hover:scale-110 transition">
                  {feature.icon}
                </div>
                <h3 className="text-lg sm:text-xl font-bold mb-2">{feature.title}</h3>
                <p className="text-slate-300 text-sm sm:text-base">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Products Showcase */}
      <section id="products" className="py-12 sm:py-20 px-3 sm:px-6 overflow-x-hidden">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-10 sm:mb-16">
            <h2 className="text-2xl sm:text-3xl lg:text-4xl font-bold mb-2 sm:mb-4">Our Products</h2>
            <p className="text-slate-300 text-sm sm:text-base lg:text-lg">
              A complete ecosystem of interconnected devices
            </p>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8">
            {[
              { name: 'Nova Phone X1', category: 'Smartphone', emoji: '📱' },
              { name: 'Nova Laptop Pro', category: 'Computer', emoji: '💻' },
              { name: 'Nova Tablet', category: 'Tablet', emoji: '⌨️' },
              { name: 'Nova Speaker', category: 'Audio', emoji: '🔊' },
              { name: 'Nova Earbuds', category: 'Wearable', emoji: '🎧' },
              { name: 'Nova Smartwatch', category: 'Wearable', emoji: '⌚' },
            ].map((product, idx) => (
              <div
                key={idx}
                className="bg-gradient-to-br from-slate-800/50 to-slate-700/30 border border-slate-600/50 rounded-xl p-6 sm:p-8 hover:border-blue-500/50 transition cursor-pointer group"
              >
                <div className="text-4xl sm:text-5xl mb-4 group-hover:scale-110 transition">{product.emoji}</div>
                <h3 className="text-lg sm:text-xl font-bold mb-2">{product.name}</h3>
                <p className="text-slate-400 text-xs sm:text-sm mb-4">{product.category}</p>
                <div className="flex items-center gap-2 text-blue-400 group-hover:gap-3 transition">
                  <span className="text-sm sm:text-base">Learn more</span>
                  <ArrowRight size={16} />
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="py-12 sm:py-20 px-3 sm:px-6 bg-gradient-to-b from-slate-800/30 to-transparent overflow-x-hidden">
        <div className="max-w-6xl mx-auto">
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 sm:gap-8">
            {[
              { label: 'Products', value: '6+' },
              { label: 'Global Users', value: '10M+' },
              { label: 'Awards', value: '50+' },
              { label: 'Countries', value: '120+' },
            ].map((stat, idx) => (
              <div key={idx} className="text-center">
                <div className="text-3xl sm:text-4xl font-bold text-blue-400 mb-1 sm:mb-2">{stat.value}</div>
                <div className="text-slate-300 text-xs sm:text-base">{stat.label}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-12 sm:py-20 px-3 sm:px-6">
        <div className="max-w-4xl mx-auto text-center">
          <div className="bg-gradient-to-r from-blue-500/20 to-purple-500/20 border border-blue-500/30 rounded-2xl p-6 sm:p-12">
            <h2 className="text-2xl sm:text-3xl font-bold mb-3 sm:mb-4">Ready to Experience the Future?</h2>
            <p className="text-slate-300 mb-6 sm:mb-8 text-sm sm:text-base lg:text-lg">
              Join millions of users who have already transformed their lives with TechNova
            </p>
            <div className="flex flex-col gap-3 sm:flex-row sm:gap-4 justify-center">
              <button className="bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 px-6 sm:px-8 py-2.5 sm:py-3 rounded-lg font-semibold transition transform hover:scale-105 text-sm sm:text-base">
                Get Started Now
              </button>
              <button className="border border-slate-400 hover:bg-slate-800 px-6 sm:px-8 py-2.5 sm:py-3 rounded-lg font-semibold transition text-sm sm:text-base">
                Contact Support
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-slate-700 py-8 px-6 mt-20">
        <div className="max-w-6xl mx-auto">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
            <div>
              <div className="flex items-center space-x-2 mb-4">
                <Zap className="text-blue-400" size={24} />
                <span className="text-lg font-bold">TechNova</span>
              </div>
              <p className="text-slate-400 text-sm">Innovating the future, today.</p>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Products</h4>
              <ul className="space-y-2 text-slate-400 text-sm">
                <li><a href="#" className="hover:text-white transition">Phones</a></li>
                <li><a href="#" className="hover:text-white transition">Computers</a></li>
                <li><a href="#" className="hover:text-white transition">Accessories</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Company</h4>
              <ul className="space-y-2 text-slate-400 text-sm">
                <li><a href="#" className="hover:text-white transition">About</a></li>
                <li><a href="#" className="hover:text-white transition">Careers</a></li>
                <li><a href="#" className="hover:text-white transition">Contact</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Legal</h4>
              <ul className="space-y-2 text-slate-400 text-sm">
                <li><a href="#" className="hover:text-white transition">Privacy</a></li>
                <li><a href="#" className="hover:text-white transition">Terms</a></li>
                <li><a href="#" className="hover:text-white transition">Support</a></li>
              </ul>
            </div>
          </div>
          <div className="border-t border-slate-700 pt-8 text-center text-slate-400 text-sm">
            <p>&copy; 2026 TechNova. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
}
