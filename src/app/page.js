import Link from "next/link";

export default function Home() {
  return (
    <div className="min-h-screen bg-zinc-50 font-sans dark:bg-black py-8 px-4">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">
            Next.js Component Generator
          </h1>
          <p className="text-lg text-gray-600 dark:text-gray-300">
            Automated tools for creating React components and Next.js pages
          </p>
        </div>

        {/* Navigation */}
        <div className="flex justify-center gap-8 mb-12">
          <Link href="/home">
            <div className="text-xl font-bold hover:text-blue-600 transition-colors cursor-pointer bg-white dark:bg-gray-800 px-6 py-3 rounded-lg shadow-md">
              Home
            </div>
          </Link>
          <Link href="/about">
            <div className="text-xl font-bold hover:text-blue-600 transition-colors cursor-pointer bg-white dark:bg-gray-800 px-6 py-3 rounded-lg shadow-md">
              About
            </div>
          </Link>
        </div>

        {/* Documentation Content */}
        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-8">
          <div className="grid md:grid-cols-2 gap-8">
            
            {/* Program 1: scaffold_component.py */}
            <div className="border border-gray-200 dark:border-gray-700 rounded-lg p-6">
              <h2 className="text-2xl font-bold text-green-600 mb-4">🚀 pyh/scaffold_component.py</h2>
              
              <h3 className="text-lg font-semibold mb-2">Purpose:</h3>
              <p className="text-gray-700 dark:text-gray-300 mb-4">
                Creates new React components with optional Next.js pages
              </p>

              <h3 className="text-lg font-semibold mb-2">Usage:</h3>
              <div className="bg-gray-100 dark:bg-gray-900 p-4 rounded mb-4">
                <code className="text-sm">python scaffold_component.py</code>
              </div>

              <h3 className="text-lg font-semibold mb-2">Workflow:</h3>
              <ol className="list-decimal list-inside text-gray-700 dark:text-gray-300 space-y-2">
                <li>Enter component name (camelCase, kebab-case, snake_case)</li>
                <li>Choose to create page (y/n)</li>
                <li>Automatic file generation</li>
              </ol>

              <h3 className="text-lg font-semibold mt-4 mb-2">Creates:</h3>
              <ul className="list-disc list-inside text-gray-700 dark:text-gray-300 space-y-1">
                <li><code>src/app/components/[name]/[Name].jsx</code></li>
                <li><code>src/app/[name]/page.jsx</code> (optional)</li>
              </ul>
            </div>

            {/* Program 2: component_manager.py */}
            <div className="border border-gray-200 dark:border-gray-700 rounded-lg p-6">
              <h2 className="text-2xl font-bold text-blue-600 mb-4">🛠️ component_manager.py</h2>
              
              <h3 className="text-lg font-semibold mb-2">Purpose:</h3>
              <p className="text-gray-700 dark:text-gray-300 mb-4">
                Adds new components to existing directories
              </p>

              <h3 className="text-lg font-semibold mb-2">Usage:</h3>
              <div className="bg-gray-100 dark:bg-gray-900 p-4 rounded mb-4">
                <code className="text-sm">python pyh/component_manager.py</code>
              </div>

              <h3 className="text-lg font-semibold mb-2">Workflow:</h3>
              <ol className="list-decimal list-inside text-gray-700 dark:text-gray-300 space-y-2">
                <li>Select from existing directories</li>
                <li>Enter new component name</li>
                <li>Automatic component creation</li>
              </ol>

              <h3 className="text-lg font-semibold mt-4 mb-2">Perfect for:</h3>
              <ul className="list-disc list-inside text-gray-700 dark:text-gray-300 space-y-1">
                <li>Adding components to feature folders</li>
                <li>Organizing related components</li>
                <li>Maintaining clean project structure</li>
              </ul>
            </div>
          </div>

          {/* Naming Conventions Section */}
          <div className="mt-8 p-6 bg-yellow-50 dark:bg-yellow-900/20 rounded-lg">
            <h3 className="text-xl font-bold text-yellow-800 dark:text-yellow-200 mb-4">
              📝 Naming Conventions
            </h3>
            <div className="grid md:grid-cols-3 gap-4 text-sm">
              <div className="text-center">
                <div className="font-semibold">camelCase</div>
                <code className="text-gray-600 dark:text-gray-400">userProfile</code>
              </div>
              <div className="text-center">
                <div className="font-semibold">kebab-case</div>
                <code className="text-gray-600 dark:text-gray-400">user-profile</code>
              </div>
              <div className="text-center">
                <div className="font-semibold">snake_case</div>
                <code className="text-gray-600 dark:text-gray-400">user_profile</code>
              </div>
            </div>
            <p className="text-center text-gray-600 dark:text-gray-400 mt-2">
              All convert to: <code className="font-semibold">UserProfile.jsx</code>
            </p>
          </div>

          {/* Quick Start Section */}
          <div className="mt-8">
            <h3 className="text-xl font-bold mb-4">⚡ Quick Start</h3>
            <div className="grid md:grid-cols-2 gap-4">
              <div className="bg-gray-100 dark:bg-gray-900 p-4 rounded">
                <h4 className="font-semibold mb-2">New Feature:</h4>
                <code className="text-sm block mb-2">python pyh/scaffold_component.py</code>
                <span className="text-sm text-gray-600 dark:text-gray-400">
                  Creates component + page
                </span>
              </div>
              <div className="bg-gray-100 dark:bg-gray-900 p-4 rounded">
                <h4 className="font-semibold mb-2">Add to Feature:</h4>
                <code className="text-sm block mb-2">python pyh/component_manager.py</code>
                <span className="text-sm text-gray-600 dark:text-gray-400">
                  Adds to existing directory
                </span>
              </div>
            </div>
          </div>

          {/* Example Section */}
          <div className="mt-8 p-6 bg-green-50 dark:bg-green-900/20 rounded-lg">
            <h3 className="text-xl font-bold text-green-800 dark:text-green-200 mb-4">
              💡 Example Usage
            </h3>
            <div className="space-y-4">
              <div>
                <p className="font-semibold">Create Contact Form:</p>
                <code className="text-sm bg-black text-white p-2 rounded block">
                  $ python scaffold_component.py<br/>
                  Enter component name: contact-form<br/>
                  Create page? y<br/>
                  ✓ Created: src/app/components/contact-form/ContactForm.jsx<br/>
                  ✓ Created: src/app/contact-form/page.jsx
                </code>
              </div>
              <div>
                <p className="font-semibold">Then add to navigation:</p>
                <code className="text-sm bg-black text-white p-2 rounded block">
                  {`<Link href="/contact-form">`}<br/>
                  &nbsp;&nbsp;{`<h1 className="text-3xl font-bold">Contact</h1>`}<br/>
                  {`</Link>`}
                </code>
              </div>
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="text-center mt-8 text-gray-500 dark:text-gray-400">
          <p>Use these tools to maintain consistent project structure and speed up development!</p>
        </div>
      </div>
    </div>
  );
}