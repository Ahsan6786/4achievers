import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

s = html.find('<section id="smart-career-tool"')
# find matching closing tag
depth = 0
e = -1
for i in range(s, len(html)):
    if html[i:i+8] == '<section':
        depth += 1
    elif html[i:i+10] == '</section>':
        depth -= 1
        if depth == 0:
            e = i + 10
            break

new_section = """    <section id="smart-career-tool" class="bg-slate-900 py-32 relative overflow-hidden font-brand">
        <!-- Abstract glowing background -->
        <div class="absolute inset-0 bg-[radial-gradient(ellipse_at_top_right,_var(--tw-gradient-stops))] from-blue-900/20 via-slate-900 to-slate-900"></div>
        <div class="absolute top-0 left-0 w-full h-full overflow-hidden pointer-events-none">
            <div class="absolute -top-[20%] -right-[10%] w-[50%] h-[50%] rounded-full bg-blue-600/10 blur-[120px]"></div>
            <div class="absolute bottom-[10%] -left-[10%] w-[40%] h-[40%] rounded-full bg-emerald-500/10 blur-[120px]"></div>
        </div>

        <div class="max-w-7xl mx-auto px-4 sm:px-6 relative z-10">
            <!-- HEADER -->
            <div class="flex flex-col md:flex-row md:items-end justify-between mb-16 gap-8 reveal-on-scroll">
                <div class="max-w-2xl">
                    <span class="text-blue-400 font-bold tracking-widest text-xs uppercase mb-4 block">Future-Proof Roles</span>
                    <h2 class="text-4xl md:text-5xl font-black text-white tracking-tight leading-tight">
                        Choose Your <span class="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-emerald-400">Career Category</span>
                    </h2>
                </div>
                <p class="text-slate-400 font-medium text-lg max-w-md">
                    Navigate through our highly curated learning paths based on industry demand, salary potential, and your current background.
                </p>
            </div>

            <!-- BENTO GRID -->
            <div class="grid grid-cols-1 md:grid-cols-12 gap-6 auto-rows-[minmax(180px,auto)]">
                
                <!-- FEATURED: DATA SCIENCE (Col span 12 or 8) -->
                <a href="data-science-course.html" class="md:col-span-8 md:row-span-2 group relative rounded-[32px] overflow-hidden bg-slate-800/40 border border-slate-700/50 backdrop-blur-xl hover:bg-slate-800 transition-all duration-500">
                    <div class="absolute inset-0 bg-gradient-to-br from-blue-500/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
                    <div class="absolute right-0 bottom-0 w-64 h-64 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')] opacity-10 mix-blend-overlay"></div>
                    
                    <div class="relative p-8 md:p-12 h-full flex flex-col justify-between">
                        <div>
                            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-xs font-bold mb-6">
                                <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span> #1 Highest Salary
                            </div>
                            <h3 class="text-3xl md:text-4xl font-black text-white mb-4 group-hover:text-blue-400 transition-colors">Data Science & AI</h3>
                            <p class="text-slate-400 font-medium text-lg max-w-md mb-8">Master predictive analytics, machine learning, and generative AI to land roles in top tech firms.</p>
                            
                            <div class="flex flex-wrap gap-6 mb-8">
                                <div>
                                    <div class="text-[10px] font-bold text-slate-500 uppercase tracking-wider mb-1">Avg Salary</div>
                                    <div class="text-xl font-black text-white">₹6-18 LPA</div>
                                </div>
                                <div>
                                    <div class="text-[10px] font-bold text-slate-500 uppercase tracking-wider mb-1">Demand</div>
                                    <div class="text-xl font-black text-emerald-400">Extreme 📈</div>
                                </div>
                            </div>
                        </div>
                        
                        <div class="flex items-center gap-4 text-blue-400 font-bold group-hover:gap-6 transition-all">
                            Start This Path <i class="fas fa-arrow-right"></i>
                        </div>
                    </div>
                </a>

                <!-- FULL STACK WEB -->
                <a href="full-stack-development-course.html" class="md:col-span-4 md:row-span-1 group relative rounded-[32px] overflow-hidden bg-slate-800/40 border border-slate-700/50 backdrop-blur-xl hover:bg-slate-800 transition-all duration-500 p-8 flex flex-col justify-between">
                    <div class="absolute inset-0 bg-gradient-to-br from-emerald-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
                    <div>
                        <div class="w-10 h-10 rounded-xl bg-emerald-500/10 text-emerald-400 flex items-center justify-center mb-4 border border-emerald-500/20">
                            <i class="fas fa-laptop-code text-lg"></i>
                        </div>
                        <h3 class="text-xl font-black text-white mb-2">Full Stack Web</h3>
                        <p class="text-slate-400 text-sm mb-4">Build scalable web applications and join as an SDE-1.</p>
                    </div>
                    <div class="flex justify-between items-end mt-4 pt-4 border-t border-slate-700/50">
                        <div>
                            <span class="block text-[10px] font-bold text-slate-500 uppercase mb-1">Salary</span>
                            <span class="text-sm font-black text-white">₹5-15 LPA</span>
                        </div>
                        <i class="fas fa-arrow-right text-slate-600 group-hover:text-emerald-400 transition-colors"></i>
                    </div>
                </a>

                <!-- DATA ENGINEERING -->
                <a href="data-engineering-training.html" class="md:col-span-4 md:row-span-1 group relative rounded-[32px] overflow-hidden bg-slate-800/40 border border-slate-700/50 backdrop-blur-xl hover:bg-slate-800 transition-all duration-500 p-8 flex flex-col justify-between">
                    <div class="absolute inset-0 bg-gradient-to-br from-orange-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
                    <div>
                        <div class="w-10 h-10 rounded-xl bg-orange-500/10 text-orange-400 flex items-center justify-center mb-4 border border-orange-500/20">
                            <i class="fas fa-database text-lg"></i>
                        </div>
                        <h3 class="text-xl font-black text-white mb-2">Data Engineering</h3>
                        <p class="text-slate-400 text-sm mb-4">Build robust big data pipelines and infrastructure.</p>
                    </div>
                    <div class="flex justify-between items-end mt-4 pt-4 border-t border-slate-700/50">
                        <div>
                            <span class="block text-[10px] font-bold text-slate-500 uppercase mb-1">Salary</span>
                            <span class="text-sm font-black text-white">₹7-20 LPA</span>
                        </div>
                        <i class="fas fa-arrow-right text-slate-600 group-hover:text-orange-400 transition-colors"></i>
                    </div>
                </a>

                <!-- SOFTWARE TESTING -->
                <a href="software-testing-course.html" class="md:col-span-4 md:row-span-1 group relative rounded-[32px] overflow-hidden bg-slate-800/40 border border-slate-700/50 backdrop-blur-xl hover:bg-slate-800 transition-all duration-500 p-8 flex flex-col justify-between">
                    <div class="absolute inset-0 bg-gradient-to-br from-blue-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
                    <div>
                        <div class="w-10 h-10 rounded-xl bg-blue-500/10 text-blue-400 flex items-center justify-center mb-4 border border-blue-500/20">
                            <i class="fas fa-bug text-lg"></i>
                        </div>
                        <h3 class="text-xl font-black text-white mb-2">Software Testing</h3>
                        <p class="text-slate-400 text-sm mb-4">Ensure software quality as a QA or Automation Engineer.</p>
                    </div>
                    <div class="flex justify-between items-end mt-4 pt-4 border-t border-slate-700/50">
                        <div>
                            <span class="block text-[10px] font-bold text-slate-500 uppercase mb-1">Beginner Friendly</span>
                        </div>
                        <i class="fas fa-arrow-right text-slate-600 group-hover:text-blue-400 transition-colors"></i>
                    </div>
                </a>

                <!-- PYTHON DEV -->
                <a href="python-training-course.html" class="md:col-span-4 md:row-span-1 group relative rounded-[32px] overflow-hidden bg-slate-800/40 border border-slate-700/50 backdrop-blur-xl hover:bg-slate-800 transition-all duration-500 p-8 flex flex-col justify-between">
                    <div class="absolute inset-0 bg-gradient-to-br from-yellow-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
                    <div>
                        <div class="w-10 h-10 rounded-xl bg-yellow-500/10 text-yellow-400 flex items-center justify-center mb-4 border border-yellow-500/20">
                            <i class="fab fa-python text-lg"></i>
                        </div>
                        <h3 class="text-xl font-black text-white mb-2">Python Dev</h3>
                        <p class="text-slate-400 text-sm mb-4">The perfect entry into tech with versatile scripting.</p>
                    </div>
                    <div class="flex justify-between items-end mt-4 pt-4 border-t border-slate-700/50">
                        <div>
                            <span class="block text-[10px] font-bold text-slate-500 uppercase mb-1">Demand</span>
                            <span class="text-sm font-black text-white">Steady 📊</span>
                        </div>
                        <i class="fas fa-arrow-right text-slate-600 group-hover:text-yellow-400 transition-colors"></i>
                    </div>
                </a>

                <!-- NETWORKING -->
                <a href="networking-course.html" class="md:col-span-4 md:row-span-1 group relative rounded-[32px] overflow-hidden bg-slate-800/40 border border-slate-700/50 backdrop-blur-xl hover:bg-slate-800 transition-all duration-500 p-8 flex flex-col justify-between">
                    <div class="absolute inset-0 bg-gradient-to-br from-indigo-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
                    <div>
                        <div class="w-10 h-10 rounded-xl bg-indigo-500/10 text-indigo-400 flex items-center justify-center mb-4 border border-indigo-500/20">
                            <i class="fas fa-network-wired text-lg"></i>
                        </div>
                        <h3 class="text-xl font-black text-white mb-2">Networking</h3>
                        <p class="text-slate-400 text-sm mb-4">Manage and secure enterprise IT infrastructures.</p>
                    </div>
                    <div class="flex justify-between items-end mt-4 pt-4 border-t border-slate-700/50">
                        <div>
                            <span class="block text-[10px] font-bold text-slate-500 uppercase mb-1">Salary</span>
                            <span class="text-sm font-black text-white">₹4-12 LPA</span>
                        </div>
                        <i class="fas fa-arrow-right text-slate-600 group-hover:text-indigo-400 transition-colors"></i>
                    </div>
                </a>
                
            </div>
            
        </div>
    </section>"""

new_html = html[:s] + new_section + html[e:]

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print('Updated index.html career section')
