// Checks every composite action against .claude/rules/composite-actions.md and the README steps.
// Needs the `yaml` package and ShellCheck on the PATH. Exit 0 = clean, 1 = problems found, 127 = ShellCheck is missing.

import { execFileSync, spawnSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { basename, dirname } from 'node:path';
import { parse } from 'yaml';

const KEBAB = /^[a-z][a-z0-9]*(-[a-z0-9]+)*$/;
// A same-repository action, a full commit SHA, or a container image digest.
const PINNED =
    /^(\$\/.+|[^.].*@[0-9a-f]{40}|docker:\/\/.+@sha256:[0-9a-f]{64})$/;

const problems = [];
const report = (file, message) => problems.push(`${file}: ${message}`);
const read = (file) => (existsSync(file) ? readFileSync(file, 'utf8') : '');

function shellcheck(file, script) {
    const result = spawnSync(
        'shellcheck',
        ['--shell=sh', '--format=gcc', '-'],
        { input: script, encoding: 'utf8' }
    );
    if (result.error) {
        console.error(
            'ShellCheck is not installed. Follow the Development section of README.md.'
        );
        process.exit(127);
    }
    for (const line of (result.stdout + result.stderr)
        .split('\n')
        .filter(Boolean)) {
        report(file, line.replace(/^-:/, 'script line '));
    }
}

function checkInterface(file, action) {
    if (!action.name) report(file, 'add a name');
    if (!action.description) report(file, 'add a description');
    for (const [id, input] of Object.entries(action.inputs ?? {})) {
        if (!KEBAB.test(id)) report(file, `input "${id}" is not kebab-case`);
        if (!input?.description)
            report(file, `input "${id}" has no description`);
        if (input?.required !== true && input?.default === undefined)
            report(file, `optional input "${id}" has no default`);
    }
    for (const [id, output] of Object.entries(action.outputs ?? {})) {
        if (!KEBAB.test(id)) report(file, `output "${id}" is not kebab-case`);
        if (!output?.description)
            report(file, `output "${id}" has no description`);
        if (!output?.value) report(file, `output "${id}" has no value`);
    }
}

function checkSteps(file, action) {
    if (action.runs?.using !== 'composite')
        report(file, 'set runs.using to composite');
    for (const [index, step] of (action.runs?.steps ?? []).entries()) {
        const where = `${file} step ${step.id ?? step.name ?? index + 1}`;
        if (step.uses && !PINNED.test(step.uses))
            report(where, `pin "${step.uses}" to a full commit SHA`);
        if (!step.run) continue;
        if (step.shell !== 'sh') report(where, 'set shell to sh');
        if (step.run.includes('${{'))
            report(where, 'pass the ${{ }} value through env');
        // GitHub runs the step with `sh -e`. Same line, so that the reported line numbers stay correct.
        shellcheck(where, `set -e; ${step.run}`);
    }
}

function checkCompanions(file, name) {
    if (!KEBAB.test(name))
        report(
            file,
            'move the action to a kebab-case directory at the repository root'
        );
    if (!existsSync(`${name}/README.md`)) report(file, `add ${name}/README.md`);
    if (!existsSync(`.github/workflows/test-${name}.yml`))
        report(file, `add .github/workflows/test-${name}.yml`);
    if (!read('README.md').includes(`](${name}/README.md)`))
        report(file, 'add a row to Available actions in README.md');
    const updates = parse(read('.github/dependabot.yml'))?.updates ?? [];
    if (!updates.some((update) => update.directories?.includes(`/${name}`))) {
        report(file, `add /${name} to directories in .github/dependabot.yml`);
    }
}

const files = execFileSync(
    'git',
    ['ls-files', '--cached', '--others', '--exclude-standard'],
    { encoding: 'utf8' }
)
    .split('\n')
    .filter((file) => file && existsSync(file));

for (const file of files) {
    if (basename(file) === 'action.yaml')
        report(file, 'rename the file to action.yml');
    if (basename(file) === 'action.yml') {
        const action = parse(read(file)) ?? {};
        checkInterface(file, action);
        checkSteps(file, action);
        checkCompanions(file, dirname(file));
    }
    if (file.endsWith('.sh')) {
        const script = read(file);
        if (!script.startsWith('#!/bin/sh\n'))
            report(file, 'start the script with #!/bin/sh');
        if (!/^set -eu$/m.test(script)) report(file, 'add set -eu');
        shellcheck(file, script);
    }
}

if (problems.length > 0) {
    console.error(problems.join('\n'));
    process.exit(1);
}
