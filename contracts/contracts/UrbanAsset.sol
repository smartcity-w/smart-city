// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

contract UrbanAsset is ERC721, Ownable {
    uint256 private _nextTokenId = 1;
    mapping(uint256 => string) public assetMetadata;

    constructor(address initialOwner)
        ERC721("Urban Infrastructure Asset", "UIA")
        Ownable(initialOwner)
    {}

    function registerAsset(address operator, string calldata metadataURI)
        external
        onlyOwner
        returns (uint256 tokenId)
    {
        tokenId = _nextTokenId++;
        assetMetadata[tokenId] = metadataURI;
        _safeMint(operator, tokenId);
    }
}
