import os

template_path = '/Users/ahsanimamkhan/Desktop/final 4/templates/course-template.html'
with open(template_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_presence_section = """        <!-- Our Presence Section -->
        <div class="mb-12 px-2">
            <h3 class="text-white text-3xl font-black flex items-center gap-4">
                <span class="w-12 h-1.5 bg-blue-600 rounded-full"></span>
                Our Global Training Hubs
            </h3>
            <p class="text-slate-400 mt-3 text-base max-w-2xl leading-relaxed">Experience world-class learning infrastructure at our state-of-the-art centers across India and the USA.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-20">
            <!-- Noida -->
            <div class="group relative bg-slate-900/40 backdrop-blur-xl border border-white/5 rounded-[2.5rem] p-8 transition-all duration-500 hover:-translate-y-2 hover:bg-slate-800/60 hover:shadow-[0_20px_50px_rgba(37,99,235,0.2)] overflow-hidden">
                <div class="absolute top-0 right-0 w-40 h-40 bg-blue-600/10 rounded-full -mr-20 -mt-20 blur-3xl group-hover:bg-blue-600/20 transition-colors"></div>
                
                <div class="relative z-10">
                    <div class="flex items-center justify-between mb-8">
                        <div class="w-14 h-14 bg-blue-600/20 rounded-2xl flex items-center justify-center border border-blue-500/30 group-hover:scale-110 transition-transform">
                            <i class="fas fa-city text-blue-400 text-xl"></i>
                        </div>
                        <span class="px-4 py-1.5 bg-blue-500/10 text-blue-400 text-[10px] font-black uppercase tracking-[0.2em] rounded-full border border-blue-500/20">Headquarters</span>
                    </div>
                    
                    <h4 class="text-white text-2xl font-bold mb-4 tracking-tight group-hover:text-blue-400 transition-colors">4Achievers Noida</h4>
                    <p class="text-slate-400 text-sm leading-relaxed mb-8 line-clamp-2">A-27D, Sector 16, Near Sector 16 Metro Station, Noida, Uttar Pradesh</p>
                    
                    <div class="space-y-5 mb-10">
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-phone-alt text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">9311765521</span>
                        </div>
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-envelope text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">noida@4achievers.in</span>
                        </div>
                    </div>
                    
                    <a href="https://share.google/ULfeN1WO4GllkmBiv" target="_blank" class="flex items-center justify-between w-full p-5 bg-white/5 border border-white/10 rounded-2xl text-white text-sm font-bold hover:bg-blue-600 hover:border-blue-500 transition-all group/btn shadow-xl">
                        <span>Get Directions</span>
                        <i class="fas fa-arrow-right group-hover/btn:translate-x-1 transition-transform"></i>
                    </a>
                </div>
            </div>

            <!-- Lakshmi Nagar -->
            <div class="group relative bg-slate-900/40 backdrop-blur-xl border border-white/5 rounded-[2.5rem] p-8 transition-all duration-500 hover:-translate-y-2 hover:bg-slate-800/60 hover:shadow-[0_20px_50px_rgba(16,185,129,0.2)] overflow-hidden">
                <div class="absolute top-0 right-0 w-40 h-40 bg-emerald-600/10 rounded-full -mr-20 -mt-20 blur-3xl group-hover:bg-emerald-600/20 transition-colors"></div>
                
                <div class="relative z-10">
                    <div class="flex items-center justify-between mb-8">
                        <div class="w-14 h-14 bg-emerald-600/20 rounded-2xl flex items-center justify-center border border-emerald-500/30 group-hover:scale-110 transition-transform">
                            <i class="fas fa-map-marker-alt text-emerald-400 text-xl"></i>
                        </div>
                        <span class="px-4 py-1.5 bg-emerald-500/10 text-emerald-400 text-[10px] font-black uppercase tracking-[0.2em] rounded-full border border-emerald-500/20">Delhi NCR</span>
                    </div>
                    
                    <h4 class="text-white text-2xl font-bold mb-4 tracking-tight group-hover:text-emerald-400 transition-colors">Lakshmi Nagar</h4>
                    <p class="text-slate-400 text-sm leading-relaxed mb-8 line-clamp-2">Block DA-10 2nd floor, Shakarpur, Near Nirman Vihar Metro, Delhi</p>
                    
                    <div class="space-y-5 mb-10">
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-phone-alt text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">9311765521</span>
                        </div>
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-envelope text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">lakshminagar@4achievers.in</span>
                        </div>
                    </div>
                    
                    <a href="https://share.google/kz8aAUrfGM4WDCw7r" target="_blank" class="flex items-center justify-between w-full p-5 bg-white/5 border border-white/10 rounded-2xl text-white text-sm font-bold hover:bg-emerald-600 hover:border-emerald-500 transition-all group/btn shadow-xl">
                        <span>Get Directions</span>
                        <i class="fas fa-arrow-right group-hover/btn:translate-x-1 transition-transform"></i>
                    </a>
                </div>
            </div>

            <!-- Saket -->
            <div class="group relative bg-slate-900/40 backdrop-blur-xl border border-white/5 rounded-[2.5rem] p-8 transition-all duration-500 hover:-translate-y-2 hover:bg-slate-800/60 hover:shadow-[0_20px_50px_rgba(249,115,22,0.2)] overflow-hidden">
                <div class="absolute top-0 right-0 w-40 h-40 bg-orange-600/10 rounded-full -mr-20 -mt-20 blur-3xl group-hover:bg-orange-600/20 transition-colors"></div>
                
                <div class="relative z-10">
                    <div class="flex items-center justify-between mb-8">
                        <div class="w-14 h-14 bg-orange-600/20 rounded-2xl flex items-center justify-center border border-orange-500/30 group-hover:scale-110 transition-transform">
                            <i class="fas fa-building text-orange-400 text-xl"></i>
                        </div>
                        <span class="px-4 py-1.5 bg-orange-500/10 text-orange-400 text-[10px] font-black uppercase tracking-[0.2em] rounded-full border border-orange-500/20">South Delhi</span>
                    </div>
                    
                    <h4 class="text-white text-2xl font-bold mb-4 tracking-tight group-hover:text-orange-400 transition-colors">Saket : Delhi</h4>
                    <p class="text-slate-400 text-sm leading-relaxed mb-8 line-clamp-2">Plot No. 28, 1st Floor, Sheesham Courtyard, M.B. Road, Saket, Delhi</p>
                    
                    <div class="space-y-5 mb-10">
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-phone-alt text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">9311765521</span>
                        </div>
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-envelope text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">saket@4achievers.in</span>
                        </div>
                    </div>
                    
                    <a href="https://share.google/88Vh6t0FvymaJhMGc" target="_blank" class="flex items-center justify-between w-full p-5 bg-white/5 border border-white/10 rounded-2xl text-white text-sm font-bold hover:bg-orange-600 hover:border-orange-500 transition-all group/btn shadow-xl">
                        <span>Get Directions</span>
                        <i class="fas fa-arrow-right group-hover/btn:translate-x-1 transition-transform"></i>
                    </a>
                </div>
            </div>

            <!-- Mumbai -->
            <div class="group relative bg-slate-900/40 backdrop-blur-xl border border-white/5 rounded-[2.5rem] p-8 transition-all duration-500 hover:-translate-y-2 hover:bg-slate-800/60 hover:shadow-[0_20px_50px_rgba(168,85,247,0.2)] overflow-hidden">
                <div class="absolute top-0 right-0 w-40 h-40 bg-purple-600/10 rounded-full -mr-20 -mt-20 blur-3xl group-hover:bg-purple-600/20 transition-colors"></div>
                
                <div class="relative z-10">
                    <div class="flex items-center justify-between mb-8">
                        <div class="w-14 h-14 bg-purple-600/20 rounded-2xl flex items-center justify-center border border-purple-500/30 group-hover:scale-110 transition-transform">
                            <i class="fas fa-umbrella text-purple-400 text-xl"></i>
                        </div>
                        <span class="px-4 py-1.5 bg-purple-500/10 text-purple-400 text-[10px] font-black uppercase tracking-[0.2em] rounded-full border border-purple-500/20">Maharashtra</span>
                    </div>
                    
                    <h4 class="text-white text-2xl font-bold mb-4 tracking-tight group-hover:text-purple-400 transition-colors">4Achievers Mumbai</h4>
                    <p class="text-slate-400 text-sm leading-relaxed mb-8 line-clamp-2">220, Omega Business Park, Wagle Estate, Thane West, Maharashtra</p>
                    
                    <div class="space-y-5 mb-10">
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-phone-alt text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">9311765521</span>
                        </div>
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-envelope text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">mumbai@4achievers.in</span>
                        </div>
                    </div>
                    
                    <a href="https://share.google/P3XcBpWP2a9M2iOjH" target="_blank" class="flex items-center justify-between w-full p-5 bg-white/5 border border-white/10 rounded-2xl text-white text-sm font-bold hover:bg-purple-600 hover:border-purple-500 transition-all group/btn shadow-xl">
                        <span>Get Directions</span>
                        <i class="fas fa-arrow-right group-hover/btn:translate-x-1 transition-transform"></i>
                    </a>
                </div>
            </div>

            <!-- Mohali -->
            <div class="group relative bg-slate-900/40 backdrop-blur-xl border border-white/5 rounded-[2.5rem] p-8 transition-all duration-500 hover:-translate-y-2 hover:bg-slate-800/60 hover:shadow-[0_20px_50px_rgba(6,182,212,0.2)] overflow-hidden">
                <div class="absolute top-0 right-0 w-40 h-40 bg-cyan-600/10 rounded-full -mr-20 -mt-20 blur-3xl group-hover:bg-cyan-600/20 transition-colors"></div>
                
                <div class="relative z-10">
                    <div class="flex items-center justify-between mb-8">
                        <div class="w-14 h-14 bg-cyan-600/20 rounded-2xl flex items-center justify-center border border-cyan-500/30 group-hover:scale-110 transition-transform">
                            <i class="fas fa-laptop text-cyan-400 text-xl"></i>
                        </div>
                        <span class="px-4 py-1.5 bg-cyan-500/10 text-cyan-400 text-[10px] font-black uppercase tracking-[0.2em] rounded-full border border-cyan-500/20">Punjab</span>
                    </div>
                    
                    <h4 class="text-white text-2xl font-bold mb-4 tracking-tight group-hover:text-cyan-400 transition-colors">4Achievers Mohali</h4>
                    <p class="text-slate-400 text-sm leading-relaxed mb-8 line-clamp-2">5th Floor, Victory Tower, Phase 8B, Sector 74, Mohali, Punjab</p>
                    
                    <div class="space-y-5 mb-10">
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-phone-alt text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">9311765521</span>
                        </div>
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-envelope text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">mohali@4achievers.in</span>
                        </div>
                    </div>
                    
                    <a href="https://g.co/kgs/BAAusN" target="_blank" class="flex items-center justify-between w-full p-5 bg-white/5 border border-white/10 rounded-2xl text-white text-sm font-bold hover:bg-cyan-600 hover:border-cyan-500 transition-all group/btn shadow-xl">
                        <span>Get Directions</span>
                        <i class="fas fa-arrow-right group-hover/btn:translate-x-1 transition-transform"></i>
                    </a>
                </div>
            </div>

            <!-- Dehradun -->
            <div class="group relative bg-slate-900/40 backdrop-blur-xl border border-white/5 rounded-[2.5rem] p-8 transition-all duration-500 hover:-translate-y-2 hover:bg-slate-800/60 hover:shadow-[0_20px_50px_rgba(234,179,8,0.2)] overflow-hidden">
                <div class="absolute top-0 right-0 w-40 h-40 bg-yellow-600/10 rounded-full -mr-20 -mt-20 blur-3xl group-hover:bg-yellow-600/20 transition-colors"></div>
                
                <div class="relative z-10">
                    <div class="flex items-center justify-between mb-8">
                        <div class="w-14 h-14 bg-yellow-600/20 rounded-2xl flex items-center justify-center border border-yellow-500/30 group-hover:scale-110 transition-transform">
                            <i class="fas fa-mountain text-yellow-400 text-xl"></i>
                        </div>
                        <span class="px-4 py-1.5 bg-yellow-500/10 text-yellow-400 text-[10px] font-black uppercase tracking-[0.2em] rounded-full border border-yellow-500/20">Uttarakhand</span>
                    </div>
                    
                    <h4 class="text-white text-2xl font-bold mb-4 tracking-tight group-hover:text-yellow-400 transition-colors">Dehradun Hub</h4>
                    <p class="text-slate-400 text-sm leading-relaxed mb-8 line-clamp-2">The Vedas, Building 30, 4th Floor, Ballupur Chowk, Dehradun</p>
                    
                    <div class="space-y-5 mb-10">
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-phone-alt text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">8595953967</span>
                        </div>
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-envelope text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">dehradun@4achievers.in</span>
                        </div>
                    </div>
                    
                    <a href="https://share.google/COvFcbOdQIvueCqW2" target="_blank" class="flex items-center justify-between w-full p-5 bg-white/5 border border-white/10 rounded-2xl text-white text-sm font-bold hover:bg-yellow-600 hover:border-yellow-500 transition-all group/btn shadow-xl">
                        <span>Get Directions</span>
                        <i class="fas fa-arrow-right group-hover/btn:translate-x-1 transition-transform"></i>
                    </a>
                </div>
            </div>

            <!-- USA -->
            <div class="group relative bg-slate-900/40 backdrop-blur-xl border border-white/5 rounded-[2.5rem] p-8 transition-all duration-500 hover:-translate-y-2 hover:bg-slate-800/60 hover:shadow-[0_20px_50px_rgba(239,68,68,0.2)] overflow-hidden">
                <div class="absolute top-0 right-0 w-40 h-40 bg-red-600/10 rounded-full -mr-20 -mt-20 blur-3xl group-hover:bg-red-600/20 transition-colors"></div>
                
                <div class="relative z-10">
                    <div class="flex items-center justify-between mb-8">
                        <div class="w-14 h-14 bg-red-600/20 rounded-2xl flex items-center justify-center border border-red-500/30 group-hover:scale-110 transition-transform">
                            <i class="fas fa-globe-americas text-red-400 text-xl"></i>
                        </div>
                        <span class="px-4 py-1.5 bg-red-500/10 text-red-400 text-[10px] font-black uppercase tracking-[0.2em] rounded-full border border-red-500/20">International</span>
                    </div>
                    
                    <h4 class="text-white text-2xl font-bold mb-4 tracking-tight group-hover:text-red-400 transition-colors">Dallas, USA</h4>
                    <p class="text-slate-400 text-sm leading-relaxed mb-8 line-clamp-2">Suits 3643, 539 W. Commerce St, Dallas, Texas, USA</p>
                    
                    <div class="space-y-5 mb-10">
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-phone-alt text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">International Support</span>
                        </div>
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 rounded-xl bg-slate-800/50 flex items-center justify-center text-slate-400 border border-white/5">
                                <i class="fas fa-envelope text-sm"></i>
                            </div>
                            <span class="text-slate-300 text-sm font-semibold tracking-wide">usa@4achievers.com</span>
                        </div>
                    </div>
                    
                    <a href="#" class="flex items-center justify-between w-full p-5 bg-white/5 border border-white/10 rounded-2xl text-white text-sm font-bold hover:bg-red-600 hover:border-red-500 transition-all group/btn shadow-xl">
                        <span>Get Directions</span>
                        <i class="fas fa-arrow-right group-hover/btn:translate-x-1 transition-transform"></i>
                    </a>
                </div>
            </div>

            <!-- Virtual Learning -->
            <div class="group relative bg-gradient-to-br from-blue-600 to-indigo-700 rounded-[2.5rem] p-8 transition-all duration-500 hover:-translate-y-2 hover:shadow-[0_20px_50px_rgba(37,99,235,0.4)] overflow-hidden">
                <div class="absolute -bottom-12 -right-12 w-64 h-64 bg-white/10 rounded-full blur-3xl group-hover:bg-white/20 transition-colors"></div>
                
                <div class="relative z-10 h-full flex flex-col justify-between">
                    <div>
                        <div class="w-14 h-14 bg-white/20 rounded-2xl flex items-center justify-center border border-white/30 mb-8">
                            <i class="fas fa-video text-white text-xl"></i>
                        </div>
                        <h4 class="text-white text-3xl font-black mb-4 tracking-tighter leading-tight">Virtual<br/>Learning Campus</h4>
                        <p class="text-white/80 text-sm leading-relaxed mb-8">Join live interactive sessions with global experts. 100% Online & Flexible.</p>
                    </div>
                    
                    <button onclick="openLeadForm('Inquiry for Online Course')" class="flex items-center justify-center gap-3 w-full py-5 bg-white rounded-2xl text-blue-600 text-sm font-black hover:bg-blue-50 transition-all shadow-2xl">
                        <span>Start Learning</span>
                        <i class="fas fa-play text-[10px]"></i>
                    </button>
                </div>
            </div>
        </div>"""

start_idx = 5671 
end_idx = 5951 

result = lines[:start_idx] + [new_presence_section + '\n'] + lines[end_idx:]

with open(template_path, 'w', encoding='utf-8') as f:
    f.writelines(result)

print("Success: Presence section modernized with premium glassmorphism.")
