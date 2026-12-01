module Utils

export get_test_data, get_data

using HTTP
using Gumbo

function get_input_paths(day::Int; test::Bool=false)
    filename = test ? "$(day)_task_test.txt" : "$(day)_task.txt"
    return joinpath(dirname(@__DIR__), "inputs", filename)
end

function download(url; authenticated::Bool)
    headers = ["User-Agent" => "AoC input helper (+https://github.com/henrikas-svidras/leetcode_solutions)"]
    if authenticated
        session = strip(get(ENV, "SESSION_COOKIE", ""))
        isempty(session) && error("Set SESSION_COOKIE to your Advent of Code session cookie.")
        push!(headers, "Cookie" => "session=$session")
    end

    response = HTTP.get(url, headers; redirect=false, retry=false, status_exception=false, readtimeout=30)
    response.status == 200 || error(
        "Advent of Code returned HTTP $(response.status) for $url. Check that the puzzle is unlocked and your session is valid."
    )
    return String(response.body)
end

function example_input(page)
    example_blocks = r"<pre><code>(.*?)</code></pre>"s
    example = match(example_blocks, page)
    marker = findfirst(r"For example|larger example"i, page)
    if marker !== nothing
        preferred_example = match(example_blocks, page, nextind(page, last(marker)))
        if preferred_example !== nothing
            example = preferred_example
        end
    end
    example === nothing && error("No example input found. Save the example manually in the test input file.")

    document = Gumbo.parsehtml("<pre><code>$(example.captures[1])</code></pre>")
    return join(node.text for node in Gumbo.AbstractTrees.PreOrderDFS(document.root) if node isa Gumbo.HTMLText)
end

function cache_input(path, content)
    directory = mkpath(dirname(path))
    mktemp(directory) do temporary_path, file
        write(file, content)
        close(file)
        Base.Filesystem.rename(temporary_path, path)
    end
end

function get_test_data(year::Int, day::Int; raw::Bool=false)
    path = get_input_paths(day; test=true)
    if !isfile(path)
        page = download("https://adventofcode.com/$year/day/$day"; authenticated=false)
        cache_input(path, example_input(page))
    end
    return fetch_data(year, day; test=true, raw=raw)
end

function get_data(year::Int, day::Int; raw::Bool=false)
    path = get_input_paths(day)
    if !isfile(path)
        content = download("https://adventofcode.com/$year/day/$day/input"; authenticated=true)
        cache_input(path, content)
    end
    return fetch_data(year, day; test=false, raw=raw)
end

function fetch_data(year::Int, day::Int; test::Bool=true, raw::Bool=false)
    path = get_input_paths(day; test=test)
    return raw ? read(path, String) : readlines(path)
end

end
